from pandera.typing import Series
from fields import consumer_via_summit_labels, company_response_labels, company_public_response_labels
import pandera.pandas as pa
import re


class ComplaintSchema(pa.DataFrameModel):
    #Unique identifier for the complaint
    complaint_id: Series[int] = pa.field(nullable=False, gt=0, unique=True)
    #
    product: Series[str]  = pa.field(nullable=False)
    sub_product: Series[str] = pa.field(nullable=False)
    issue: Series[str] = pa.field(nullable=False)
    sub_issue: Series[str] = pa.field(nullable=False)
    company: Series[str] = pa.field(nullable=False)
    zip_code: Series[str] = pa.field(nullable=False)
    submitted_via: Series[str] = pa.field(nullable=False, isin=consumer_via_summit_labels)
    date_received: Series[str] = pa.field(nullable=False)
    date_sent_to_company: Series[str] = pa.field(nullable=False)
    company_response_to_consumer: Series[str] = pa.field(nullable=False, isin=company_response_labels)
    company_public_response: Series[str] = pa.field(nullable=False, isin=company_public_response_labels)
    timely_response: Series[str] = pa.field(nullable=False, isin=["Yes", "No"])
    consumer_disputed: Series[str] = pa.field(nullable=False)