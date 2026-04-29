
from agents.planner import plan_task
from agents.coder import generate_code
from agents.reviewer import review_code
from core.logger import get_logger

logger = get_logger(__name__)

def run_pipeline(requirement: str):
    logger.info("Planning...")
    plan = plan_task(requirement)

    logger.info("Coding...")
    code = generate_code(plan)

    logger.info("Reviewing...")
    review = review_code(code)

    return {
        "plan": plan,
        "code": code,
        "review": review
    }
