import time
import os
from datetime import datetime

digits = {
    "0": [
        "🐐🐐🐐",
        "🐐  🐐",
        "🐐  🐐",
        "🐐  🐐",
        "🐐🐐🐐"
    ],
    "1": [
        "  🐐  ",
        "🐐🐐  ",
        "  🐐  ",
        "  🐐  ",
        "🐐🐐🐐"
    ],
    "2": [
        "🐐🐐🐐",
        "    🐐",
        "🐐🐐🐐",
        "🐐    ",
        "🐐🐐🐐"
    ],
    "3": [
        "🐐🐐🐐",
        "    🐐",
        "🐐🐐🐐",
        "    🐐",
        "🐐🐐🐐"
    ],
    "4": [
        "🐐  🐐  ",
        "🐐  🐐  ",
        "🐐🐐🐐🐐",
        "    🐐  ",
        "    🐐  "
    ],
    "5": [
        "🐐🐐🐐",
        "🐐    ",
        "🐐🐐🐐",
        "    🐐",
        "🐐🐐🐐"
    ],
    "6": [
        "🐐🐐🐐",
        "🐐    ",
        "🐐🐐🐐",
        "🐐  🐐",
        "🐐🐐🐐"
    ],
    "7": [
        "🐐🐐🐐",
        "   🐐 ",
        "  🐐  ",
        " 🐐   ",
        " 🐐   "
    ],
    "8": [
        "🐐🐐🐐🐐",
        "🐐    🐐",
        "🐐🐐🐐🐐",
        "🐐    🐐",
        "🐐🐐🐐🐐"
    ],
    "9": [
        "🐐🐐🐐",
        "🐐  🐐",
        "🐐🐐🐐",
        "    🐐",
        "🐐🐐🐐"
    ],
    ":": [
        "      ",
        "  🐐  ",
        "      ",
        "  🐐  ",
        "      "
    ]
}

while True:
    os.system("clear")

    current_time = datetime.now().strftime("%H:%M:%S")

    for row in range(5):
        for character in current_time:
            print(digits[character][row], end="  ")
        print()

    time.sleep(1)