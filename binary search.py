import random

numbers = [40,2,6,4,12,8,10,12,16,18,14,20,24,22,26,28,30,38,32,36]
print("List acak   :", numbers)


numbers.sort()
print("List terurut:", numbers)
print()


def binary_search_iterative(arr, target):
    """Binary search iteratif — pakai loop biasa."""
    left, right = 0, len(arr) - 1

    while left <= right:
        mid = (left + right) // 2

        if arr[mid] == target:
            return mid                  # ketemu, kembalikan indeks
        elif arr[mid] < target:
            left = mid + 1              # cari di separuh kanan
        else:
            right = mid - 1             # cari di separuh kiri

    return -1                           # tidak ditemukan


def binary_search_recursive(arr, target, left, right):
    """Binary search rekursif — memanggil dirinya sendiri."""
    if left > right:
        return -1                       # base case: tidak ditemukan

    mid = (left + right) // 2

    if arr[mid] == target:
        return mid
    elif arr[mid] < target:
        return binary_search_recursive(arr, target, mid + 1, right)
    else:
        return binary_search_recursive(arr, target, left, mid - 1)

print("      Ketik angka untuk dicari")
print("  Ketik 'quit' atau 'q' untuk keluar")
print("_" * 40)

while True:
    user_input = input("\nCari angka: ").strip()

    
    if user_input.lower() in ("quit", "q", "exit"):
        print("Keluar dari program. Sampai jumpa!")
        break

    # Validasi input
    if not user_input.lstrip("-").isdigit():
        print("  Input tidak valid. Masukkan angka bulat.")
        continue

    target = int(user_input)

    # Jalankan kedua metode
    idx_iter = binary_search_iterative(numbers, target)
    idx_recu = binary_search_recursive(numbers, target, 0, len(numbers) - 1)

    print(f"\n  List       : {numbers}")

    if idx_iter != -1:
        print(f"  [Iteratif]   Angka {target} DITEMUKAN di indeks {idx_iter}")
        print(f"  [Rekursif]   Angka {target} DITEMUKAN di indeks {idx_recu}")
    else:
        print(f"  [Iteratif]   Angka {target} TIDAK ditemukan dalam list")
        print(f"  [Rekursif]   Angka {target} TIDAK ditemukan dalam list")