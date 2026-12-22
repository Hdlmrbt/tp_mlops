
import logging
import os
import secrets
import time
import uuid

from collections import defaultdict, deque

import joblib
import pandas as pd

from fastapi import Depends, FastAPI, HTTPException, Security
from fastapi.security import APIKeyHeader
from pydantic import BaseModel, ConfigDict, Field


# ==========================================
# CONFIGURATION
# ==========================================

VERSION_MODELE = "1.0.0"

CLE_API = os.environ["API_KEY"]  # Secret lu dans l'environnement

LIMITE = int(os.getenv("LIMITE_PAR_MINUTE", "60"))

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s"
)

journal = logging.getLogger("fraude-api")

# Charge le modèle une seule fois au démarrage
modele = joblib.load("models/model.pkl")

app = FastAPI(
    title="API de détection de fraude",
    version=VERSION_MODELE
)


# ==========================================
# SCHEMAS PYDANTIC
# ==========================================

class Transaction(BaseModel):
    """Données reçues par l'API."""

    model_config = ConfigDict(extra="forbid")

    montant: float = Field(
        gt=0,
        le=1_000_000,
        description="Montant en MAD"
    )

    anciennete: int = Field(
        ge=0,
        le=600,
        description="Ancienneté du compte, en mois"
    )

    freq_24h: int = Field(
        ge=0,
        le=500,
        description="Opérations sur les dernières 24 heures"
    )

    nuit: int = Field(
        ge=0,
        le=1,
        description="1 si l'opération a lieu la nuit"
    )


class Prediction(BaseModel):
    """Réponse renvoyée par l'API."""

    fraude: bool
    probabilite: float
    version_modele: str
    id_requete: str


# ==========================================
# AUTHENTIFICATION PAR CLE API
# ==========================================

schema_cle = APIKeyHeader(
    name="X-API-Key",
    auto_error=False
)


def verifier_cle(cle: str | None = Security(schema_cle)):
    """Vérifie la clé API."""

    if not cle or not secrets.compare_digest(cle, CLE_API):
        raise HTTPException(
            status_code=401,
            detail="Clé d'API absente ou invalide"
        )

    return cle


# ==========================================
# LIMITATION DU DEBIT (RATE LIMITING)
# ==========================================

appels = defaultdict(deque)


def limiter_debit(cle: str = Depends(verifier_cle)):
    """Limite le nombre de requêtes par minute et par clé."""

    maintenant = time.time()
    fenetre = appels[cle]

    # Supprime les appels datant de plus d'une minute
    while fenetre and maintenant - fenetre[0] > 60:
        fenetre.popleft()

    if len(fenetre) >= LIMITE:
        raise HTTPException(
            status_code=429,
            detail="Trop de requêtes, réessayez dans une minute"
        )

    fenetre.append(maintenant)


# ==========================================
# ROUTES
# ==========================================

@app.get("/health")
def health():
    """Vérifie que l'API fonctionne."""

    return {
        "statut": "ok",
        "modele_charge": modele is not None
    }


@app.get(
    "/v1/model-info",
    dependencies=[Depends(limiter_debit)]
)
def model_info():
    """Retourne les informations sur le modèle."""

    return {
        "version_modele": VERSION_MODELE,
        "variables": list(modele.feature_names_in_)
    }


@app.post(
    "/v1/predict",
    response_model=Prediction,
    dependencies=[Depends(limiter_debit)]
)
def predict(t: Transaction):
    """Effectue une prédiction de fraude."""

    debut = time.perf_counter()

    X = pd.DataFrame([t.model_dump()])

    p = float(modele.predict_proba(X)[0, 1])

    rid = uuid.uuid4().hex[:8]

    duree = (time.perf_counter() - debut) * 1000

    # Journalisation sans données personnelles
    journal.info(
        "prediction id=%s version=%s proba=%.4f duree_ms=%.1f",
        rid,
        VERSION_MODELE,
        p,
        duree
    )

    return Prediction(
        fraude=p > 0.5,
        probabilite=round(p, 4),
        version_modele=VERSION_MODELE,
        id_requete=rid
    )
