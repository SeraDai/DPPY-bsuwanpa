import json
import os


def find_scene_index(scenes, scene_id):
    """Find the index of a scene by its ID (returns -1 if not found)."""
    for idx, scene in enumerate(scenes):
        if scene["id"].lower() == scene_id.lower():
            return idx
    return -1


def parse_int_in_range(raw_value, min_val, max_val):
    """Convert raw input to an integer within [min_val, max_val], or return None."""
    try:
        value = int(raw_value)
        if value < min_val or value > max_val:
            return None
        return value
    except ValueError:
        return None


def get_default_scenes():
    """Default storyline: Online chat -> Good looks IRL -> Toxic behavior -> Breakup -> Back to Mom's house."""
    return [
        {
            "id": "SC01",
            "title": "Late Night Online Spark",
            "speaker": "William",
            "line": "Still awake, John? Talking with you feels easy. I do not open up to people easily.",
            "choices": [
                {
                    "text": "1) Reply thoughtfully and talk about shared interests",
                    "result": "John and William chat until dawn as warm feelings grow quickly online.",
                },
                {
                    "text": "2) Suggest a voice call to get to know each other better",
                    "result": "Their voices make the conversation flow even more naturally, as if they have known each other for years.",
                },
            ],
            "plays": 0,
        },
        {
            "id": "SC02",
            "title": "Meeting in Person (Looks Great IRL)",
            "speaker": "John (inner thought)",
            "line": "Damn... William looks even better in person. His looks and charm are hard to take my eyes off.",
            "choices": [
                {
                    "text": "1) Walk up with a smile and invite him for coffee",
                    "result": "The first date goes smoothly and sweetly. His good looks match his photos and spark a fast relationship.",
                },
                {
                    "text": "2) Compliment him honestly while feeling a bit nervous",
                    "result": "William smirks and walks alongside him. John feels like he has finally found the right person.",
                },
            ],
            "plays": 0,
        },
        {
            "id": "SC03",
            "title": "True Colors After Dating Longer (Toxic Reality)",
            "speaker": "William",
            "line": "Why can't you even handle something this simple, John? Stop acting childish. If you don't like it, find someone else!",
            "choices": [
                {
                    "text": "1) Stay calm and explain patiently",
                    "result": "[TOXIC] Patience only invites more pressure. Harsh words and mood swings become a daily routine.",
                },
                {
                    "text": "2) Stay quiet and hold the hurt inside",
                    "result": "[TOXIC] Early sweetness turns into heavy tension. Good looks cannot hide bad behavior forever.",
                },
            ],
            "plays": 0,
        },
        {
            "id": "SC04",
            "title": "The Breaking Point and Breakup",
            "speaker": "William",
            "line": "Enough, John. I'm tired of this. Let's end it here. Don't message me again; it's a waste of time.",
            "choices": [
                {
                    "text": "1) Reply calmly 'Okay... I understand' and walk away",
                    "result": "[DRAMA] A cold breakup ends the relationship instantly, leaving behind heartbreak and pain.",
                },
                {
                    "text": "2) Try to talk things through, only to be brushed off coldly",
                    "result": "[DRAMA] Holding on hurts even more. John stands frozen with an empty feeling inside.",
                },
            ],
            "plays": 0,
        },
        {
            "id": "SC05",
            "title": "Going Back to Mom's House",
            "speaker": "John's Mom",
            "line": "You're back, John... It's okay, son. Rest at Mom's house for a while. You don't have to force yourself anymore.",
            "choices": [
                {
                    "text": "1) Set the bag down, hug Mom tightly, and let all the tears out",
                    "result": "[ENDING - HOME] John cries freely. The warmest and safest place is still Mom's house.",
                },
                {
                    "text": "2) Sit quietly at the dining table with Mom and share what happened",
                    "result": "[ENDING - HOME] Mom serves food and rubs his back gently. The heartache is still fresh, but John is not alone.",
                },
            ],
            "plays": 0,
        },
    ]


def add_scene(scenes, scene_id, title, speaker, line, choice_a, result_a, choice_b, result_b):
    """Add a new dialogue scene (returns True on success, False if ID already exists)."""
    if find_scene_index(scenes, scene_id) != -1:
        return False

    new_scene = {
        "id": scene_id.strip(),
        "title": title.strip(),
        "speaker": speaker.strip(),
        "line": line.strip(),
        "choices": [
            {"text": choice_a.strip(), "result": result_a.strip()},
            {"text": choice_b.strip(), "result": result_b.strip()},
        ],
        "plays": 0,
    }
    scenes.append(new_scene)
    return True


def view_scenes(scenes):
    """Display all scenes in the story."""
    if not scenes:
        print("\n[!] No scenes available yet. Add one from Menu 1.")
        return

    print("\n--- All Scenes (John & William) ---")
    for idx, scene in enumerate(scenes, start=1):
        print(
            f"{idx}. [{scene['id']}] {scene['title']} "
            f"(Speaker: {scene['speaker']} | Plays: {scene['plays']})"
        )


def play_scene(scenes):
    """Play a selected dialogue scene and record choice outcome."""
    if not scenes:
        print("\n[!] No scenes available to play.")
        return

    scene_id = input("Enter scene ID to play (e.g., SC01 to SC05): ").strip()
    idx = find_scene_index(scenes, scene_id)
    if idx == -1:
        print("[!] Scene ID not found.")
        return

    scene = scenes[idx]
    if not scene["line"] or len(scene["choices"]) < 2:
        print("[!] This scene is missing a dialogue line or choices and cannot be played.")
        return

    print(f"\n=== [{scene['id']}] {scene['title']} ===")
    print(f"{scene['speaker']}: \"{scene['line']}\"")
    print(f"  {scene['choices'][0]['text']}")
    print(f"  {scene['choices'][1]['text']}")

    pick = parse_int_in_range(input("Choose an option (1 or 2): ").strip(), 1, 2)
    if pick is None:
        print("[!] Please enter 1 or 2 only. Canceling scene playback.")
        return

    chosen = scene["choices"][pick - 1]
    scene["plays"] += 1
    print(f"\n-> Outcome: {chosen['result']}")
    print(f"(Total plays for this scene: {scene['plays']})")


def delete_scene(scenes):
    """Delete a scene by ID (prevents deleting opening scene SC01)."""
    if not scenes:
        print("\n[!] No scenes available to delete.")
        return

    scene_id = input("Enter scene ID to delete: ").strip()
    idx = find_scene_index(scenes, scene_id)
    if idx == -1:
        print("[!] Scene ID not found.")
        return

    if scenes[idx]["id"].upper() == "SC01":
        print("[!] Cannot delete the opening scene (SC01).")
        return

    removed = scenes.pop(idx)
    print(f"[OK] Deleted scene [{removed['id']}] {removed['title']}.")


def search_and_summarize(scenes, story_stats):
    """Search scenes by speaker or dialogue keyword and display summary statistics."""
    if not scenes:
        print("\n[!] No data available to search or summarize.")
        return

    keyword = input("Enter speaker or dialogue keyword (leave blank for summary only): ").strip().lower()
    matches = []
    for scene in scenes:
        if keyword in scene["speaker"].lower() or keyword in scene["line"].lower():
            matches.append(scene)

    print(f"\n--- Search Results ({len(matches)} found) ---")
    for m in matches:
        print(f"- [{m['id']}] {m['title']} | {m['speaker']}: \"{m['line']}\"")

    total_plays = sum(s["plays"] for s in scenes)
    most_played = max(scenes, key=lambda s: s["plays"])
    story_stats["total_scenes"] = len(scenes)
    story_stats["total_plays"] = total_plays

    print("\n--- Story Summary (Bonus) ---")
    print(f"- Total scenes: {story_stats['total_scenes']}")
    print(f"- Total plays across all scenes: {story_stats['total_plays']}")
    print(f"- Most played scene: [{most_played['id']}] {most_played['title']} ({most_played['plays']} plays)")


def save_story(scenes, filename="john_william_story.json"):
    """Save all scenes to a JSON file (Bonus)."""
    try:
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(scenes, f, ensure_ascii=False, indent=2)
        print(f"[OK] Saved story data to '{filename}'.")
    except OSError as e:
        print(f"[!] Failed to save file: {e}")


def load_story(filename="john_william_story.json"):
    """Load scenes from a JSON file if present, otherwise return default scenes (Bonus)."""
    if not os.path.exists(filename):
        return get_default_scenes()
    try:
        with open(filename, "r", encoding="utf-8") as f:
            data = json.load(f)
        if isinstance(data, list) and len(data) > 0:
            return data
        return get_default_scenes()
    except (OSError, json.JSONDecodeError):
        print("[!] Could not read data file. Loading default scenes instead.")
        return get_default_scenes()


def print_menu():
    """Print the main menu."""
    print("\n===================================================")
    print("   JOHN & WILLIAM: ONLINE TO DRAMA DIALOGUE STUDIO")
    print("====================")

    print("1. Add a new scene")
    print("2. View all scenes")
    print("3. Play a dialogue scene")
    print("4. Search dialogue & view summary")
    print("5. Delete a scene")
    print("6. Save story to JSON (Bonus)")
    print("7. Exit")


def main():
    scenes = load_story()
    story_stats = {"total_scenes": len(scenes), "total_plays": 0}

    while True:
        print_menu()
        choice = input("Select an option (1-7): ").strip()

        if choice == "1":
            scene_id = input("Scene ID (e.g., SC06): ").strip()
            title = input("Scene title: ").strip()
            speaker = input("Speaker name: ").strip()
            line = input("Dialogue line: ").strip()
            choice_a = input("Choice 1: ").strip()
            result_a = input("Outcome for Choice 1: ").strip()
            choice_b = input("Choice 2: ").strip()
            result_b = input("Outcome for Choice 2: ").strip()

            if not all([scene_id, title, speaker, line, choice_a, result_a, choice_b, result_b]):
                print("[!] Please fill in all fields. Blank values are not allowed.")
            elif not add_scene(scenes, scene_id, title, speaker, line, choice_a, result_a, choice_b, result_b):
                print("[!] Scene ID already exists. Duplicate IDs are not allowed.")
            else:
                print("[OK] New dialogue scene added.")

        elif choice == "2":
            view_scenes(scenes)

        elif choice == "3":
            play_scene(scenes)

        elif choice == "4":
            search_and_summarize(scenes, story_stats)

        elif choice == "5":
            delete_scene(scenes)

        elif choice == "6":
            save_story(scenes)

        elif choice == "7":
            save_story(scenes)
            print("Exiting program. Hope John recovers soon!")
            break

        else:
            print("[!] Please choose a valid menu option from 1 to 7.")





print("1. Add a new scene")
print("2. View all scenes")
print("3. Play a dialogue scene")
print("4. Search dialogue & view summary")
print("5. Delete a scene")
print("6. Save story to JSON (Bonus)")
print("7. Exit")


def main():
    scenes = load_story()
    story_stats = {"total_scenes": len(scenes), "total_plays": 0}

    while True:
        print_menu()
        choice = input("Select an option (1-7): ").strip()

        if choice == "1":
            scene_id = input("Scene ID (e.g., SC06): ").strip()
            title = input("Scene title: ").strip()
            speaker = input("Speaker name: ").strip()
            line = input("Dialogue line: ").strip()
            choice_a = input("Choice 1: ").strip()
            result_a = input("Outcome for Choice 1: ").strip()
            choice_b = input("Choice 2: ").strip()
            result_b = input("Outcome for Choice 2: ").strip()

            if not all([scene_id, title, speaker, line, choice_a, result_a, choice_b, result_b]):
                print("[!] Please fill in all fields. Blank values are not allowed.")
            elif not add_scene(scenes, scene_id, title, speaker, line, choice_a, result_a, choice_b, result_b):
                print("[!] Scene ID already exists. Duplicate IDs are not allowed.")
            else:
                print("[OK] New dialogue scene added.")

        elif choice == "2":
            view_scenes(scenes)

        elif choice == "3":
            play_scene(scenes)

        elif choice == "4":
            search_and_summarize(scenes, story_stats)

        elif choice == "5":
            delete_scene(scenes)

        elif choice == "6":
            save_story(scenes)

        elif choice == "7":
            save_story(scenes)
            print("Exiting program. Hope John recovers soon!")
            break

        else:
            print("[!] Please choose a valid menu option from 1 to 7.")


if __name__ == "__main__":
    main()