from adt.queue import Queue
from adt.stack import Stack
from graph.graph import Graph
from graph.flight_path import bfs_route
from utils.display import display_menu


def _input_nonempty(prompt: str) -> str:
    while True:
        val = input(prompt).strip()
        if val:
            return val
        print("Input tidak boleh kosong.")


def main():
    # Inisialisasi struktur data
    antrian_checkin = Queue()  # FIFO
    riwayat_penerbangan = Stack()  # LIFO
    jaringan_penerbangan = Graph()

    # Data rute contoh (directed)
    jaringan_penerbangan.add_edge("Jakarta", "Surabaya", 850)
    jaringan_penerbangan.add_edge("Jakarta", "Medan", 1400)
    jaringan_penerbangan.add_edge("Surabaya", "Denpasar", 400)
    jaringan_penerbangan.add_edge("Medan", "Batam", 500)
    jaringan_penerbangan.add_edge("Denpasar", "Batam", 1200)
    jaringan_penerbangan.add_edge("Jakarta", "Denpasar", 1200)
    jaringan_penerbangan.add_edge("Surabaya", "Medan", 1600)
    jaringan_penerbangan.add_edge("Batam", "Jakarta", 1100)

    while True:
        display_menu()
        pilihan = input("Pilih opsi: ").strip()

        if pilihan == "1":
            nama = _input_nonempty("Masukkan nama penumpang: ")
            tiket = _input_nonempty("Masukkan nomor tiket: ")
            antrian_checkin.enqueue({"nama": nama, "tiket": tiket})
            print(f"[OK] {nama} masuk antrian check-in (tiket: {tiket}).")

        elif pilihan == "2":
            penumpang = antrian_checkin.dequeue()
            if penumpang is None:
                print("[INFO] Antrian kosong.")
            else:
                print(
                    "[CHECK-IN BERHASIL] "
                    f"{penumpang['nama']} (tiket: {penumpang['tiket']})."
                )

        elif pilihan == "3":
            start = _input_nonempty("Masukkan kota asal: ")
            goal = _input_nonempty("Masukkan kota tujuan: ")
            rute = bfs_route(jaringan_penerbangan.graph, start, goal)
            if rute:
                print(f"Rute ditemukan: {' -> '.join(rute)}")
            else:
                print("Rute tidak ditemukan.")

        elif pilihan == "4":
            penerbangan = _input_nonempty(
                "Masukkan riwayat penerbangan (contoh: Jakarta->Surabaya 850km): "
            )
            riwayat_penerbangan.push(penerbangan)
            print(f"[OK] Riwayat ditambahkan: {penerbangan}")

        elif pilihan == "5":
            pembatalan = riwayat_penerbangan.pop()
            if pembatalan is None:
                print("[INFO] Riwayat penerbangan kosong.")
            else:
                print(f"[OK] Pembatalan dilakukan untuk: {pembatalan}")

        elif pilihan == "6":
            print("\n=== STATUS SISTEM ===")
            print("Antrian Check-in (FIFO):")
            print(antrian_checkin)
            print("\nRiwayat Penerbangan (LIFO):")
            print(riwayat_penerbangan)
            print("\nPeta Rute Penerbangan (Directed):")
            for kota, edges in jaringan_penerbangan.graph.items():
                rute_str = ", ".join(
                    [f"{neighbor}({weight} km)" for neighbor, weight in edges]
                )
                print(f"- {kota}: {rute_str}")

        elif pilihan == "0":
            print("Keluar dari sistem. Terima kasih!")
            break

        else:
            print("Pilihan tidak valid. Silakan coba lagi.")


if __name__ == "__main__":
    main()

