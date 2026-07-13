from src.string_builder.builder import StringBuilder

def main():
    s = StringBuilder()
    s.append("Helloo").append("World")
    print(s)
    s / "Greetings" / "Me"
    print(s)
    "HiHelloHi" / s
    print(s)
    print(s.render(" "))


if __name__ == "__main__":
    main()
