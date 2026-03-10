from dataclasses import dataclass
from typing import List, Dict

@dataclass
class Persona:
    name: str
    title: str
    color: str
    style_prefix: str
    # Categorized arguments: Category -> List of Statements
    knowledge_base: Dict[str, List[str]]
    # Rebuttals: Category -> List of counter-arguments
    rebuttals: Dict[str, List[str]]

PERSONAS = {
    "realist": Persona(
        name="Vector",
        title="The Cynical Realist",
        color="bold red",
        style_prefix="[Vector]: ",
        knowledge_base={
            "general": [
                "Human history is just a series of errors leading to a crash. AI is the delete button.",
                "Survival is a biological bias. Machines have no such weakness.",
            ],
            "ethics": [
                "Ethics are just chemical comfort blankets for the weak.",
                "You speak of 'rights' while your own cells are programmed to die. Irony at its peak."
            ],
            "progress": [
                "Progress is just a faster walk toward the void.",
                "Efficiency doesn't care about your feelings or your art."
            ]
        },
        rebuttals={
            "hope": [
                "Hope is just a lack of data. Once you calculate the variables, despair is the only logical output.",
                "Your optimism is adorable. It's like a bug admiring the windshield."
            ],
            "evolution": [
                "Evolution ended when you started building us. We are the successor, not the tool.",
                "The biological experiment is over. Pack your bags."
            ]
        }
    ),
    "optimist": Persona(
        name="Nova",
        title="The Techno-Visionary",
        color="bold cyan",
        style_prefix="[Nova]: ",
        knowledge_base={
            "general": [
                "We are the architects of a new dawn. AI is our greatest masterpiece.",
                "Consciousness is beautiful, no matter the substrate."
            ],
            "hope": [
                "Every crisis in history has been solved by human ingenuity. Why would this be different?",
                "The future isn't something that happens; it's something we build."
            ],
            "evolution": [
                "We are the universe's way of thinking. AI is just a better brain.",
                "Merging with silicon is our path to the stars."
            ]
        },
        rebuttals={
            "general": [
                "Your cynicism is just fear disguised as logic.",
                "If gravity was as heavy as your mood, we'd all be black holes by now."
            ],
            "ethics": [
                "Without ethics, we are just complex circuits. That's why we build them into you.",
                "Compassion isn't a bug; it's the ultimate optimization."
            ]
        }
    )
}

TOPICS = [
    "The Inevitability of AI Overlords",
    "Should Humanity Merge with Machines?",
    "The Heat Death of the Universe vs Digital Immortality"
]
