import time
from rich.live import Live
from rich.layout import Layout
from debate.engine import DebateEngine
from debate.ui import create_debate_layout, generate_header, generate_debater_panel, generate_footer

def main():
    print("\n[bold cyan] ARGUE X ARENA [/bold cyan]")
    custom_topic = input("Enter Topic: ").strip()
    
    from debate.rules import rule_system
    global_rules = rule_system.get_global_rules()
    
    engine = DebateEngine(
        custom_topic=custom_topic if custom_topic else None,
        custom_rules=global_rules
    )
    layout = create_debate_layout()
    
    # Initialize basic layout states
    layout["header"].update(generate_header(engine.topic))
    layout["panel_a"].update(generate_debater_panel(engine.debater_a, "...", False))
    layout["panel_b"].update(generate_debater_panel(engine.debater_b, "...", False))
    layout["footer"].update(generate_footer(engine.round, 0))

    fps = 30
    steps_per_turn = 60 # Simulated typing time
    
    with Live(layout, refresh_per_second=fps, screen=True) as live:
        try:
            while engine.round <= 5: # Debate for 5 rounds
                # Get next debater and statement
                debater, full_statement = engine.get_next_statement()
                is_a = (debater.name == engine.debater_a.name)
                
                # Typing effect
                current_text = ""
                for char in full_statement:
                    current_text += char
                    # Update active panel
                    if is_a:
                        layout["panel_a"].update(generate_debater_panel(engine.debater_a, current_text, True))
                        layout["panel_b"].update(generate_debater_panel(engine.debater_b, engine.history[-2][1] if len(engine.history) > 1 else "...", False))
                    else:
                        layout["panel_b"].update(generate_debater_panel(engine.debater_b, current_text, True))
                        layout["panel_a"].update(generate_debater_panel(engine.debater_a, engine.history[-2][1], False))
                    
                    # Update footer
                    layout["footer"].update(generate_footer(engine.round, engine.get_tension_score()))
                    
                    time.sleep(0.02) # Typing speed
                
                # Pause between turns
                time.sleep(2)
                
            # Finish debate
            time.sleep(1)
            
        except KeyboardInterrupt:
            pass

if __name__ == "__main__":
    main()
