"""Story engine shared by the Discord bot and the email bot.
Edit SCENES to change the story. Each choice is (label, next_scene_id).
kind: None = normal scene, "lose" / "win" = ending."""

SCENES = {
    "start": {"emoji": "⏰", "title": "SURVIVE MONDAY",
              "text": "It's 7:40 AM. Your exam starts at 8:00. Can you make it on time?",
              "choices": [("Play", "wake")]},
    "wake": {"emoji": "😴", "title": "The alarm didn't ring",
             "text": "You wake up with a jolt. Clock: 7:40. School is 15 minutes away.",
             "choices": [("Run out without breakfast", "street"), ("Grab a quick breakfast", "breakfast")]},
    "street": {"emoji": "🛣️", "title": "On the street",
               "text": "The bus pulls up... and your friend rides past on a bike yelling: \"Hop on!\"",
               "choices": [("Take the bus", "bus"), ("Jump on the bike", "bike")]},
    "breakfast": {"emoji": "🍳", "title": "Express breakfast",
                  "text": "Mom sees the time and says: \"I'll take you on the scooter, let's go.\"",
                  "choices": [("Accept the ride", "scooter"), ("\"No, I'll run\"", "street")]},
    "bus": {"emoji": "🚌", "title": "Total traffic jam",
            "text": "The bus hasn't moved in 5 minutes. It's 7:50.",
            "choices": [("Get off and run through the market", "market"), ("Wait for traffic to clear", "late")]},
    "bike": {"emoji": "🚲", "title": "Pssshhh!",
             "text": "Flat tire. You spot a park that's a shortcut... and a sleeping dog.",
             "choices": [("Cut through the park", "park"), ("Try to fix the tire", "late")]},
    "scooter": {"emoji": "🏍️", "title": "Mom and the scooter",
                "text": "Mom stops in front of the market: \"One second, I need tortillas.\"",
                "choices": [("\"Mom, hurry up!\"", "door"), ("Use the time to buy candy", "secret")]},
    "market": {"emoji": "🧺", "title": "The market",
               "text": "There's a low wall at the back, and a man with a wheelbarrow blocking the aisle.",
               "choices": [("Jump over the wall", "door"), ("Go all the way around", "late")]},
    "park": {"emoji": "🐕", "title": "The dog wakes up",
             "text": "It stares at you. It growls. You have a bread roll in your backpack.",
             "choices": [("Throw the bread", "door"), ("Run for it", "dog")]},
    "door": {"emoji": "🏫", "title": "7:59",
             "text": "You're at the classroom door. The teacher has their back turned, writing on the board.",
             "choices": [("Tiptoe in", "win"), ("Yell \"I MADE IT!\"", "loud")]},
    "late": {"kind": "lose", "emoji": "🔒", "title": "THE END: You're late",
             "text": "It's 8:05. The door is locked and the exam started without you.",
             "choices": [("Try again", "wake")]},
    "dog": {"kind": "lose", "emoji": "🐶", "title": "THE END: Dog 1 - You 0",
            "text": "The dog was faster than it looked. Your backpack didn't make it.",
            "choices": [("Try again", "wake")]},
    "loud": {"kind": "lose", "emoji": "📣", "title": "THE END: Too loud",
             "text": "The whole class turns around. The teacher smiles: \"Great, come up front and present.\"",
             "choices": [("Try again", "wake")]},
    "win": {"kind": "win", "emoji": "🏆", "title": "YOU SURVIVED MONDAY!",
            "text": "You sit down just as the teacher hands out the exam. You're a legend. (Hint: there's a secret ending...)",
            "choices": [("Play again", "start")]},
    "secret": {"kind": "win", "emoji": "🍬", "title": "SECRET ENDING: Candy diplomacy",
               "text": "You're late... but you hand out candy to the whole class. The teacher softens up and postpones the exam.",
               "choices": [("Play again", "start")]},
}


def get_scene(scene_id):
    return SCENES.get(scene_id, SCENES["start"])


def validate():
    """Checks that every choice points to an existing scene."""
    for sid, s in SCENES.items():
        for label, target in s["choices"]:
            assert target in SCENES, f"{sid} -> '{target}' does not exist"
    return True


if __name__ == "__main__":
    validate()
    print(f"OK: {len(SCENES)} scenes")
