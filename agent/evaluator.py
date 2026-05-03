class Evaluator:
    def should_continue(self, score: float):
        if score >= 0.8:
            return "stop"
        return "continue"