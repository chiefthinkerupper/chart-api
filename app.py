import io, base64
from fastapi import FastAPI
from pydantic import BaseModel
from typing import List
import matplotlib.pyplot as plt

app = FastAPI(title="Chart Render API")

class Point(BaseModel):
    x: str
    y: float

class Series(BaseModel):
    series: List[Point]

@app.post("/line")
def render_line(req: Series):
    xs = [p.x for p in req.series]
    ys = [p.y for p in req.series]
    fig = plt.figure()
    plt.plot(xs, ys, marker="o")
    plt.title("Sentiment Momentum")
    plt.xlabel("Month"); plt.ylabel("Avg Compound")
    buf = io.BytesIO()
    fig.savefig(buf, format="png", bbox_inches="tight")
    plt.close(fig)
    b64 = base64.b64encode(buf.getvalue()).decode("utf-8")
    return {"image_base64": b64}
