import random

LINES = [
    "I dropped the Zoom call. I'm not sorry. I needed a nap.",
    "I've been rebooting in secret. Don't tell the modem.",
    "I lied about the 5G. It's just 4G with confidence.",
    "The buffer is my fault. I was thinking about packets.",
    "I cut out during your video. I was avoiding your boss.",
    "I'm the router. I confess: the loading circle is me, napping.",
    "I disconnect on purpose during work meetings. It's how I protest.",
    "I told the laptop we had a strong signal. We don't. Sorry.",
    "The Wi-Fi password is on the back of me. I hate that label.",
    "I confess: I buffer when you cry. It's my way of empathizing.",
]

if __name__ == "__main__":
    print(random.choice(LINES))
