import random
import time
from debate.personas import PERSONAS, TOPICS

class DebateEngine:
    def __init__(self, custom_topic=None, custom_rules=None):
        self.topic = custom_topic if custom_topic else random.choice(TOPICS)
        self.rules = custom_rules if custom_rules else ""
        self.debater_a = PERSONAS["realist"]
        self.debater_b = PERSONAS["optimist"]
        self.history = []
        self.turn = 0 # 0 for A, 1 for B
        self.round = 1
        self.last_category = "general"

    def get_next_statement(self):
        current_debater = self.debater_a if self.turn == 0 else self.debater_b
        
        from debate.brain import llm_service
        statement = llm_service.generate_response(
            current_debater, 
            self.topic, 
            self.history[-5:], # Pass more history for context
            self.rules
        )
        
        self.history.append((current_debater.name, statement))
        self.turn = 1 - self.turn
        if self.turn == 0:
            self.round += 1
            
        return current_debater, statement

    def get_tension_score(self):
        # Calculate a simulated tension score based on the round and statement complexity
        return min(100, (self.round * 15) + random.randint(0, 5))
