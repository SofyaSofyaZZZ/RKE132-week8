from read_from_file import read_data
from fight import calculate_hit


def main():
    hero = read_data("data/heroes.txt")
    villain = read_data("data/villains.txt")

    hero_weapon = read_data("data/weapons.txt")
    villain_weapon = read_data("data/weapons.txt")

    hero_hit = calculate_hit(hero, hero_weapon)
    villain_hit = calculate_hit(villain, villain_weapon)

    print(f"Hero: {hero} with {hero_weapon} (hit: {hero_hit})")
    print(f"Villain: {villain} with {villain_weapon} (hit: {villain_hit})")

    if hero_hit > villain_hit:
        print("Hero wins!")
    elif villain_hit > hero_hit:
        print("Villain wins!")
    else:
        print("It's a draw!")


if __name__ == "__main__":
    main()
