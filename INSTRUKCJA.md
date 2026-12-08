# Bot z memami – instrukcja krok po kroku

Bot odpowiada na wiadomość **pls meme** napisaną na kanale tekstowym: wrzuca losowego mema
(bez NSFW) z Reddita (r/memes, r/wholesomememes, r/dankmemes, r/ProgrammerHumor).

Do dodania bota na serwer potrzebujesz uprawnienia **Zarządzanie serwerem** na tym serwerze
(masz je na pewno, jeśli to Twój serwer).

---

## Krok 1. Utwórz bota na stronie Discorda

1. Wejdź na https://discord.com/developers/applications i zaloguj się swoim kontem Discord.
2. Kliknij **New Application** (prawy górny róg).
3. Wpisz nazwę, np. `Memiarz`, zaznacz zgodę na regulamin i kliknij **Create**.
4. (Opcjonalnie) W zakładce **General Information** możesz wgrać obrazek – to będzie avatar bota.

## Krok 2. Włącz bota i skopiuj token

1. W menu po lewej kliknij **Bot**.
2. Przewiń do sekcji **Privileged Gateway Intents** i włącz przełącznik
   **MESSAGE CONTENT INTENT**. Kliknij **Save Changes** na dole.
   *(Bez tego bot nie „widzi” treści wiadomości i nie zareaguje na pls meme.)*
3. Na górze tej samej strony kliknij **Reset Token**, potwierdź **Yes, do it!**
   (może poprosić o kod z aplikacji lub hasło).
4. Kliknij **Copy** – token jest teraz w schowku.

> **Token to hasło bota.** Nie wysyłaj go nikomu, nie wklejaj na czacie ani na Discordzie.
> Jeśli wycieknie – wróć tu i kliknij **Reset Token** jeszcze raz.

## Krok 3. Wpisz token do pliku `.env`

1. Otwórz folder `C:\Bot Discord Memy`.
2. Kliknij prawym przyciskiem plik **`.env`** → **Otwórz za pomocą** → **Notatnik**.
3. Zamień tekst `tutaj_wklej_token_bota` na skopiowany token (Ctrl+V). Ma wyjść jedna linia:
   `DISCORD_TOKEN=MTIz...długi_ciąg_znaków`
   bez spacji i bez cudzysłowów.
4. Zapisz (Ctrl+S) i zamknij Notatnik.

## Krok 4. Dodaj bota na swój serwer

1. Wróć na stronę z kroku 1, w menu po lewej kliknij **OAuth2**.
2. Przewiń do **OAuth2 URL Generator**.
3. W **Scopes** zaznacz **bot**.
4. Niżej, w **Bot Permissions**, zaznacz:
   - **View Channels**
   - **Send Messages**
   - **Embed Links**
   - **Read Message History**
5. Na samym dole skopiuj **Generated URL** (przycisk **Copy**).
6. Wklej ten link w przeglądarce, wybierz swój serwer z listy, kliknij **Kontynuuj** → **Autoryzuj**.
7. Bot pojawi się na liście członków serwera (na razie jako offline – to normalne).

## Krok 5. Uruchom bota

1. W folderze `C:\Bot Discord Memy` kliknij dwa razy **`start.bat`**.
2. Otworzy się czarne okno. Gdy zobaczysz napis
   `Bot działa jako Memiarz#1234. Napisz na kanale: pls meme` – bot jest online.
3. **Nie zamykaj tego okna** – zamknięcie okna wyłącza bota.

## Krok 6. Sprawdź

Na dowolnym kanale tekstowym serwera napisz:

```
pls meme
```

Bot odpowie losowym memem. Wielkość liter nie ma znaczenia (`PLS MEME` też działa).

---

## Gdy coś nie działa

| Objaw | Co zrobić |
|---|---|
| Okno od razu pokazuje `Brak tokenu` | Token nie jest wpisany w `.env` (krok 3). |
| `Improper token has been passed` | Token jest zły lub ucięty. Zrób **Reset Token** i wklej nowy (krok 2–3). |
| `PrivilegedIntentsRequired` | Nie włączono **MESSAGE CONTENT INTENT** (krok 2, punkt 2). |
| Bot online, ale milczy | Sprawdź, czy bot ma na tym kanale prawo widzieć kanał i pisać (ustawienia kanału → Uprawnienia). |
| `Nie udało się pobrać mema` | Chwilowy problem z serwerem memów – spróbuj za minutę. |
| `python` nie jest rozpoznawany | Zainstaluj Pythona z https://www.python.org/downloads/ (zaznacz **Add python.exe to PATH**). |

## Ważne

- Bot działa **tylko wtedy, gdy komputer jest włączony, a okno `start.bat` otwarte**.
  Żeby działał 24/7, trzeba go wrzucić na serwer w internecie (hosting) – daj znać, pomogę.
- Memy są filtrowane po oznaczeniu NSFW z Reddita. To filtr autorów postów i moderatorów,
  więc w rzadkich przypadkach może przejść coś nieodpowiedniego.
