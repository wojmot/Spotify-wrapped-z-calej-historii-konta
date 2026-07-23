# 🎵 Spotify wrapped z całej historii konta

Cześć! Ten projekt to "Spotify wrapped" dla całej historii konta. Zamiast czekać na koniec roku, stworzyłem narzędzie, które pozwala przeanalizować całą historię słuchania muzyki na koncie Spotify (od samego początku jego istnienia!). 

Projekt łączy w sobie **Pythona** (do pobrania i wyczyszczenia danych oraz połączenia się z API Last.fm) oraz **Power BI** (do stworzenia interaktywnego, analitycznego dashboardu w trybie Dark Mode). 

Szczególną informacją zwrotną w tym projekcie jest **Wskaźnik Popularności (Underground Score)** – algorytm sprawdza globalną popularność słuchanych utworów i pokazuje na wykresie, jak bardzo w danym okresie gust skłaniał się ku mainstreamowi, a jak bardzo w stronę muzycznego podziemia.

Instrukjcę znajdziesz poniżej zdjęć.

### 📸 Jak to wygląda w praktyce:
<img width="1151" height="647" alt="image" src="https://github.com/user-attachments/assets/675fec58-32d4-49bc-be07-dba3c1facff9" />
<img width="1149" height="646" alt="image" src="https://github.com/user-attachments/assets/1f754629-a886-40e3-90e5-bd2096cd72c1" />
<img width="1149" height="644" alt="image" src="https://github.com/user-attachments/assets/5400a504-4d63-4e9d-b49e-427fc873db1c" />
<img width="1150" height="647" alt="image" src="https://github.com/user-attachments/assets/2674b992-558d-470d-9da0-cb8d935f248d" />


---

## 🛠️ Czego potrzebujesz, żeby odpalić to u siebie?

Jeśli chcesz przepuścić przez ten projekt własne dane ze Spotify, potrzebujesz tylko trzech darmowych rzeczy:
1. Zainstalowanego **Pythona** (wraz z bibliotekami `pandas` i `pylast`).
2. Zainstalowanego darmowego programu **Power BI Desktop**.
3. Darmowego konta deweloperskiego na **Last.fm** (żeby zdobyć klucze API).

---

## 🚀 Instrukcja Krok po Kroku

### Krok 1: Zdobądź swoje dane ze Spotify
1. Wejdź na stronę ustawień konta Spotify (przez przeglądarkę).
2. Przejdź do zakładki **Prywatność** -> **Pobierz swoje dane**.
3. Zaznacz opcję **Rozszerzona historia przesyłania strumieniowego (Extended streaming history)**. 
4. Spotify wyśle Ci pliki na maila (może to potrwać kilka dni). Gdy je pobierzesz, wypakuj paczkę – w środku znajdziesz pliki o nazwie `Streaming_History_Audio_X.json`. Włóż je wszystkie do jednego, nowego folderu na swoim komputerze.

### Krok 2: Zdobądź darmowe klucze API Last.fm
1. Zaloguj się na Last.fm i wejdź na stronę [Create API account](https://www.last.fm/api/account/create).
2. Wypełnij krótki formularz (możesz wpisać cokolwiek).
3. Na koniec otrzymasz ciągi znaków: **API Key** oraz **Shared Secret**. Zapisz je, przydadzą się w kolejnym kroku!

### Krok 3: Uruchom skrypt (Czyszczenie Danych)
1. Pobierz plik `spotify_data_prep.py` z tego repozytorium.
2. Zainstaluj wymagane biblioteki, wpisując w konsoli (Terminalu/Wierszu poleceń): 
   `pip install pandas pylast`
3. Uruchom skrypt `spotify_data_prep.py`.
4. Konsola poprosi Cię o podanie:
   * Ścieżki do folderu, w którym trzymasz pliki JSON ze Spotify (z Kroku 1).
   * Twojego klucza API Last.fm (z Kroku 2).
   * Twojego sekretu API Last.fm (z Kroku 2).
5. Skrypt wykona całą czarną robotę. Połączy dane, pobierze brakujące statystyki, utworzy relacyjną bazę danych i wygeneruje w folderze gotowe pliki CSV.

### Krok 4: Zobacz swój Dashboard!
1. Pobierz z tego repozytorium plik o nazwie `Dashboard.pbit` (jest to pusty szablon wizualny).
2. Otwórz go w **Power BI Desktop**.
3. Program przywita Cię okienkiem z prośbą o wpisanie ścieżki do folderu. **Wpisz ścieżkę do folderu, w którym przed chwilą skrypt wygenerował pliki CSV.**
4. Kliknij "Załaduj" i poczekaj kilkanaście sekund.
5. Gotowe! Power BI przeliczy miliony kombinacji i wygeneruje Twój prywatny, interaktywny dashboard. Przeklikaj się przez strony na górnym pasku nawigacyjnym i poznaj swój muzyczny profil!

---
*Stworzone w ramach projektu analitycznego portfolio.*
