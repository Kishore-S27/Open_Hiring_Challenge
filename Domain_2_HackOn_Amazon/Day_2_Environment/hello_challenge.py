"""A small working program for Challenge 39 Week 1."""


def main():
    learner = input("What name should the program use? ").strip()
    if not learner:
        print("Hello, learner! Keep practising Python.")
    else:
        print(f"Hello, {learner}! Keep practising Python.")


if __name__ == "__main__":
    main()
