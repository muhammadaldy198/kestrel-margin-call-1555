import os
# A margin call from your own model is the coldest kind of performance review.

SENTENCE = "Next week Bitcoin rips 31% after an AI agent shorts it, gets margin-called by its own risk model, and has to buy back from the agent it fired on Monday."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
