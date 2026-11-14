import pandas as pd
import glob
import pylast
import time
import sqlite3
import os


def zaladowanie_i_czyszczenie_danych(sciezka_folderu):
    wzorzec_plikow = "Streaming_History_Audio_*.json"

    szukana_sciezka = os.path.join(sciezka_folderu, wzorzec_plikow)
    lista_plikow = glob.glob(szukana_sciezka)

    if not lista_plikow:
        print(f"Brak plików w podanej ścieżce: {sciezka_folderu}")
        return None

    lista_pojedynczych_tabel = [pd.read_json(plik) for plik in lista_plikow]
    tabela = pd.concat(lista_pojedynczych_tabel, ignore_index=True)

    tabela["min_played"] = tabela["ms_played"] / 60000
    tabela = tabela[tabela["min_played"] >= 0.16]

    tabela["warsaw_time"] = pd.to_datetime(tabela["ts"], utc=True)
    tabela["warsaw_time"] = tabela["warsaw_time"].dt.tz_convert("Europe/Warsaw")

    dane = pd.DataFrame(tabela)
    return dane


def liczba_odtworzen(artysta, tytul, network):
    try:
        track = network.get_track(artysta, tytul)
        scroble = track.get_playcount()
        time.sleep(0.2)
        return scroble
    except Exception as e:
        return None


def praca_na_last_fm(dane, klucz_api, sekret_api):
    network = pylast.LastFMNetwork(
        api_key=klucz_api,
        api_secret=sekret_api,
    )

    dane.rename(columns={
        "master_metadata_track_name": "track_name",
        "master_metadata_album_artist_name": "artists",
        "master_metadata_album_album_name": "album"
    }, inplace=True)

    dane_unikalne = dane[["track_name", "artists"]].drop_duplicates().copy()
    lista_odtworzen = []

    suma_wierszy = len(dane_unikalne)
    i = 1

    for index, utwor in dane_unikalne.iterrows():
        obecny_artysta = utwor["artists"]
        obecny_tytul = utwor["track_name"]

        odtworzenia = liczba_odtworzen(obecny_artysta, obecny_tytul, network)

        lista_odtworzen.append(odtworzenia)
        print(f"Pobieranie danych Last.fm: {obecny_tytul} - {obecny_artysta} [{i}/{suma_wierszy}]")
        i += 1

    dane_unikalne["liczba_odtworzen"] = lista_odtworzen
    print("ZAKOŃCZONO POBIERANIE DANYCH Z API")

    koncowe_dane = pd.merge(dane, dane_unikalne, on=["track_name", "artists"], how="left")

    kolumny_do_usuniecia = [
        'ip_addr', 'episode_name', 'episode_show_name', 'spotify_episode_uri',
        'audiobook_title', 'audiobook_uri', 'audiobook_chapter_uri', 'audiobook_chapter_title',
        'offline', 'offline_timestamp', 'incognito_mode', 'reason_start', 'reason_end', 'shuffle'
    ]

    koncowe_dane.drop(columns=kolumny_do_usuniecia, inplace=True, errors='ignore')
    koncowe_dane.dropna(subset=['track_name', 'liczba_odtworzen'], inplace=True)

    return koncowe_dane


def export_do_schematu_gwiazdy(koncowe_dane, folder_wyjsciowy):
    dim_artists = koncowe_dane[["artists"]].drop_duplicates().copy()
    dim_artists = dim_artists.reset_index(drop=True)
    dim_artists['artists_id'] = range(1, len(dim_artists) + 1)

    glowna_oraz_id_artysty = pd.merge(koncowe_dane, dim_artists, on="artists", how="left")

    dim_tracks = glowna_oraz_id_artysty[["track_name", "artists_id", "liczba_odtworzen"]].drop_duplicates().copy()
    dim_tracks = dim_tracks.reset_index(drop=True)
    dim_tracks["track_id"] = range(1, len(dim_tracks) + 1)

    glowna = pd.merge(glowna_oraz_id_artysty, dim_tracks, on=["track_name", "artists_id"], how="left")

    fact_streams = glowna[["track_id", "min_played", "warsaw_time"]].copy()
    fact_streams = fact_streams.reset_index(drop=True)
    fact_streams["stream_id"] = range(1, len(fact_streams) + 1)

    dim_artists.to_csv(os.path.join(folder_wyjsciowy, "dim_artists.csv"), index=False)
    dim_tracks.to_csv(os.path.join(folder_wyjsciowy, "dim_tracks.csv"), index=False)
    fact_streams.to_csv(os.path.join(folder_wyjsciowy, "fact_streams.csv"), index=False)

    conn = sqlite3.connect(os.path.join(folder_wyjsciowy, "hurtownia.db"))

    dim_artists.to_sql("dim_artists", conn, if_exists="replace", index=False)
    dim_tracks.to_sql("dim_tracks", conn, if_exists="replace", index=False)
    fact_streams.to_sql("fact_streams", conn, if_exists="replace", index=False)
    conn.close()

    print("Eksport do CSV i bazy SQLite zakończony sukcesem!")


if __name__ == "__main__":
    sciezka_folderu = input("Podaj ścieżkę folderu, w którym znajdują się pliki Spotify JSON: ").strip().strip('"')
    miejsce_zapisu = input("Podaj ścieżkę, w której ma powstać folder z tabelami dla Power BI: ").strip().strip('"')
    klucz_api = input("Podaj klucz API do Last.fm: ")
    sekret_api = input("Podaj sekret API do Last.fm: ")

    print("\n===========================================")
    print("Rozpoczęcie procesu przetwarzania danych...")

    czyszczenie_danych = zaladowanie_i_czyszczenie_danych(sciezka_folderu)

    if czyszczenie_danych is not None:
        praca_na_api = praca_na_last_fm(czyszczenie_danych, klucz_api, sekret_api)
        folder_wyjsciowy = os.path.join(miejsce_zapisu, "Folder_z_danymi")
        os.makedirs(folder_wyjsciowy, exist_ok=True)
        export_do_schematu_gwiazdy(praca_na_api, folder_wyjsciowy)
        print("Proces zakończył się sukcesem!")
        print(f"Pliki zapisano w: {os.path.abspath(folder_wyjsciowy)}")
    else:
        print("Przerwano działanie skryptu z powodu braku plików danych.")