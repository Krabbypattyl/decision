from fastapi import FastAPI
from app.services.generator import generate_options
from app.services.critic import critique_options
from app.services.ethics import ethical_review
from app.services.threshold import apply_threshold
from app.services.logger import log_decision

app = FastAPI()

from app.models import DecisionRequest

@app.post("/decide")
def decide(request: DecisionRequest):

    goal = request.goal
    background = request.background

    generated = generate_options(goal, background)
    critique = critique_options(generated)
    ethics = ethical_review(generated)

    # probabilities = [
    #     opt["success_probability"]
    #     for opt in generated["options"]
    # ]

    # threshold_result = apply_threshold(
    #     ethics["ethical_score"],
    #     probabilities
    # )

    decision_record = {
        "goal": goal,
        "generated": generated,
        "critique": critique,
        "ethics": ethics,
        # "threshold": threshold_result
    }

    log_decision(decision_record)

    return decision_record