from pydantic import BaseModel, Field
from typing import Dict


class PredictionResponse(BaseModel):

    predicted_category: str = Field(
        ...,
        description="The predicted insurance premium category"
    )

    confidence: float = Field(
        ...,
        ge=0,
        le=1,
        description="Model confidence score between 0 and 1"
    )

    class_probabilities: Dict[str, float] = Field(
        ...,
        description="Probability distribution across all possible classes"
    )

    model_config = {
        "json_schema_extra": {
            "example": {
                "predicted_category": "High",
                "confidence": 0.8432,
                "class_probabilities": {
                    "Low": 0.01,
                    "Medium": 0.15,
                    "High": 0.84
                }
            }
        }
    }