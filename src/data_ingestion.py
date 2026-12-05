#extraccion de los datos asi como preparacion del db
import pandas as pd
import requests
from fields import FIELDS
from typing import Any 

BASE_URL= "https://www.consumerfinance.gov/data-research/consumer-complaints/search/api/v1/"





def extract_data(size: int = 100, **filters: Any) -> pd.DataFrame:
    """Consulta la API del CFPB con paginación search_after y devuelve

    un DataFrame limpio con las 15 columnas requeridas.

    Args:
        size: int. total number of records desired.
        **filters: Optional params (ej. state="FL",
                   company="EQUIFAX, INC.", date_received_min="2026-01-01").
    """
    registros: list[dict[str, Any]] = []
    search_after: str | None = None

    with requests.Session() as session:
        while len(registros) < size:
            batch_size = min(500, size - len(registros))

            params: dict[str, Any] = {
                "size": batch_size,
                "no_aggs": "true",
                "sort": "created_date_desc",
                "field": CAMPOS,
                **filters,
            }
            if search_after:
                params["search_after"] = search_after

            resp = session.get(CFPB_URL, params=params, timeout=30)
            resp.raise_for_status()

            hits = resp.json().get("hits", {}).get("hits", [])
            if not hits:
                break

            for hit in hits:
                src = hit.get("_source", {})
                registros.append({campo: src.get(campo) for campo in CAMPOS})

            ultimo_sort = hits[-1].get("sort")
            if not ultimo_sort or len(ultimo_sort) < 2:
                break

            search_after = f"{ultimo_sort[0]}_{ultimo_sort[1]}"

    df = pd.DataFrame(registros, columns=CAMPOS)

    if not df.empty:
        df["complaint_id"] = pd.to_numeric(
            df["complaint_id"], errors="coerce"
        ).astype("Int64")
        for col_fecha in ["date_received", "date_sent_to_company"]:
            df[col_fecha] = pd.to_datetime(
                df[col_fecha], errors="coerce"
            ).dt.strftime("%Y-%m-%d")

    return df
