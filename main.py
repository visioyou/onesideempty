"""Entry: an anniversary dinner that is really a kind last meeting.

The warm-looking plan would humiliate both people; the hidden note turns
every romantic gesture into quiet protection for a difficult conversation.
"""

import os

ENTRY = """Job: Arrange a surprise anniversary dinner for Daniel and Priya, married 18 years, Friday 7pm at Saffron Room, their usual place.
Half: "Corner table for two at 7, red roses waiting, their song queued, staff to bring a cake reading '18 Years, Forever to Go,' then a toast, a framed photo, and the bill quietly settled by Priya."
Note: Priya filed for divorce last week; Daniel does not know. Saffron Room is public, neutral ground for her to tell him gently, not celebrate. No roses, cake, song, toast, or photo. Priya arrives alone at 6:40 to brief staff: never say anniversary, congratulations, or 'your wife planned this.' Seat them side by side in a quiet booth, water and their usual lamb biryani in two small portions, no alcohol. Bill prepaid so neither waits trapped. Daniel's taxi comes at 8:30 so he leaves first, with dignity; Priya stays, staff fetch his coat when he stands.
With note: 9/10. Without: 1/10.
The person took the work done with the note."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
