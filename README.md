# Math Service – Full Stack Calculator

Acest proiect este o aplicație full-stack care permite efectuarea de operații matematice de bază:

- `pow` (putere)
- `factorial`
- `fibonacci`

Aplicația include:
- un backend construit cu FastAPI
- un frontend modern în React (Vite)
- persistență a datelor în Oracle XE 21c (rulat în Rancher Desktop)

---

## Structură proiect

```
math_service_v2/
├── app/               # Backend FastAPI
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   └── operations.py
├── math-frontend/     # Frontend React (Vite)
│   └── ...               
├── requirements.txt   # Pachete backend
├── README.md          # Acest fișier
```

---

## Cum rulezi aplicația

### Cerințe:

- Python 3.11+
- Node.js 18+ (recomandat)
- Oracle XE 21c (rulat local sau în Rancher Desktop)
- `pip`, `npm`, `uvicorn`

---

### 1. Rulează backend-ul (FastAPI)


# Din directorul principal
cd math_service_v2

#### Activează virtualenv (dacă ai unul)
#### .venv\Scripts\activate      (Windows)

#### Instalează dependențele
pip install -r requirements.txt

#### Pornește serverul
uvicorn app.main:app --reload


 Backendul va fi disponibil pe:  
`http://localhost:8000`

 Documentația interactivă este la:  
`http://localhost:8000/docs`

---

### 2. Rulează frontend-ul (React + Vite)


cd math-frontend

#### Instalează pachetele
npm install

#### Pornește serverul frontend
npm run dev


 Frontendul va fi disponibil pe:  
`http://localhost:5173`

---


## Baza de date Oracle (Rancher Desktop)

- Imagine: `gvenzl/oracle-xe:21-slim`
- Service port: `1521` → expus pe `31521` (NodePort)
- User: `math_user`
- Parolă: `math_pass`
- Service name: `XEPDB1`


##  Exemple de request

```json
POST /calculate
{
  "operation": "pow",
  "input": {
    "base": 2,
    "exp": 4
  }
}
```

