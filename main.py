MAX_CHARS = 180

LINE = "By December 2027, an AI agent will hold more BTC than the smallest nation-state, and Bitcoin will close the year above $250,000."

def main():
    if len(LINE) > MAX_CHARS:
        raise SystemExit("line exceeds 180 chars")
    print(LINE)

if __name__ == "__main__":
    main()
