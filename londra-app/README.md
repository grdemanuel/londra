# Program Londra (Streamlit)

Site cu programul excursiei, editabil de pe telefon. Toți cei cu linkul văd aceeași versiune.

## Ce poți face
- **Program pe zile, ca într-o aplicație**: tragi cu degetul de mânerul din stânga cardului și ordinea se salvează singură; atingi cardul și se deschide fereastra de editare; butonul roșu „Adaugă activitate” deschide una nouă. Ștergere cu „Anulează”, sortare după oră, mutare în altă zi.
- **Pentru fiecare activitate**: oră, detalii, cine merge (gol = toți), loc pe hartă, rezervare/bilet, link, schiță, „seara”.
- **Locuri noi**: lipești linkul din Google Maps (inclusiv cele scurte, maps.app.goo.gl) sau scrii „lat, lng”.
- **Harta zilei**: hartă reală, cu opririle numerotate, traseul și distanța dintre ele, plus link „Traseu” în Google Maps.
- **„Urmează azi”**: în zilele excursiei apare sus următoarea activitate, după ora Londrei.
- **De bifat**: listă comună (ETA, bilete…), cu adăugat și șters.
- **Cheltuieli**: cine a plătit, între cine se împarte, și cine cui datorează.
- **Grup și setări**: membri (adaugi, redenumești, ștergi), zile, locuri salvate, cazarea, copie de siguranță (descarci și restaurezi JSON).
- **Parolă de editare**: cine are doar linkul vede programul, iar pentru modificări apeși „Editare” și scrii parola.

## Publicare (10 minute, de pe laptop)

### 1. GitHub
1. Fă-ți cont pe github.com, dacă n-ai.
2. **New repository** → nume `londra` → poate fi Private → Create.
3. **Add file → Upload files** → trage toate fișierele din arhivă (`app.py`, `icons.py`, `data.json`, `requirements.txt`, `README.md` și folderul `.streamlit`) → **Commit changes**.
   - Dacă folderul `.streamlit` nu se urcă (e ascuns), nu e grav, ține doar culorile.

### 2. Token pentru salvare
1. GitHub → poza ta → **Settings** → **Developer settings** → **Personal access tokens** → **Fine-grained tokens** → **Generate new token**.
2. Expiration: o lună. Repository access: **Only select repositories** → `londra`.
3. Permissions → Repository permissions → **Contents: Read and write**.
4. **Generate** și copiază tokenul (începe cu `github_pat_`).

### 3. Streamlit
1. Intră pe **share.streamlit.io** și conectează-te cu GitHub.
2. **Create app** → *Deploy a public app from GitHub* → repo `londra`, branch `main`, fișier `app.py`.
3. **App URL**: scrie numele dorit, de ex. `londra-emi` → linkul va fi `https://londra-emi.streamlit.app`. Îl poți schimba oricând din Settings → General.
4. **Advanced settings → Secrets** → lipește (cu datele tale):
   ```
   EDIT_PASSWORD = "parola-voastra"
   GITHUB_TOKEN = "github_pat_..."
   GITHUB_REPO = "numele-tau-github/londra"
   ```
5. **Deploy**. În 1–2 minute e gata.

### 4. Folosire
- Trimite linkul grupului. Ei văd tot, fără cont.
- Tu: **Editare** → parola → modifici. Fiecare schimbare se salvează imediat.
- Ceilalți văd modificările când deschid sau reîmprospătează pagina (sau din Editare → „Reîncarcă programul”).
- Datele se salvează în repo, pe ramura `data` (fișierul `data.json`), ca să nu se repornească aplicația la fiecare salvare. Ai și istoric complet acolo (fiecare modificare e un commit).
- Dacă aplicația „doarme” după mult timp fără vizite, apasă butonul de trezire. Durează cam 30 de secunde.

## Actualizare (când primești o versiune nouă)
Pe GitHub, în repo: **Add file → Upload files** → urci fișierele noi (`app.py`, `timeline.py`, `icons.py`, `requirements.txt`) peste cele vechi → **Commit changes**. Streamlit repornește singur aplicația în 1–2 minute. Programul vostru nu se pierde: el stă pe ramura `data`.

## Rulare locală (opțional)
```
pip install -r requirements.txt
streamlit run app.py
```
Fără secrete, salvează în `data_local.json` și nu cere parolă.
