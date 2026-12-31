"""
TUGAS APTRG

 Athillah - Simulator ATM + Transfer Antar Rekening

Syarat wajib:
- Menu interaktif (minimal 3 fitur + Keluar)
- Menggunakan List [], Tuple (), dan Dictionary {}
- Minimal 3–4 fungsi
- Penanganan eror try-except (minimal ValueError & FileNotFoundError)
- Baca & tulis file .txt (File I/O dua arah)
"""

from random import Random, randint


User  = {
    "Nama": "",
    "NomorRekening": 0,
    "Saldo": 0
}

tabList = []

def buatRek():
    return randint(100, 900)

def tambahUser():
    u = User.copy()

    print(f'=== TAMBAH USERS ===')
    try:
        u["Nama"] = str(input(f'Masukan Nama: \n'))
        u["NomorRekening"] = buatRek()
        u["Saldo"] = int(input(f'Masukan Saldo: \n'))
    except ValueError:
        print(f'Input gagal, masukan dengan tipe yang tepat atau data yang lengkap \n')
    except KeyboardInterrupt:
        print(f'Kembali ke menu \n')
        pass

    isValued = (u["Nama"] != "") or (u["NomorRekening"] != 0) or (u["Saldo"] != 0)

    if isValued:
        simpanLog(f'Menambah {u["Nama"]} berhasil')
        tabList.append(u)
    else:
        pass

    print(f'================= \n')

def transter():
    try:
        dari = int(input("Masukan pengirim: \n"))
        ke = int(input("Masukan yang dikirim: \n"))
        saldo = int(input("Masukan jumlah saldo yang dikirm: \n"))

        for u in tabList:
            if u['NomorRekening'] == dari:
                if u['Saldo'] < saldo:
                    print("Saldo kurang")
                    pass
                else:
                     u['Saldo'] =  u['Saldo'] - saldo

            if u['NomorRekening'] == ke:
                u['Saldo'] =  u['Saldo'] + saldo
                simpanLog(f'Berhasil mentransfer dari {dari} ke {ke} dengan jumlah Rp.{saldo}')


    except ValueError:
        print("Masukan data yang benar")
    except KeyboardInterrupt:
        pass



def listUser():
    print("====== LIST USER ======")
    for h in tabList:
        print(f'NAMA: {h['Nama']}, NO REK: {h['NomorRekening']}, SALDO: {h['Saldo']}')
    print("==============")

def simpanLog(val):
    try:
        with open('log.txt', 'a') as f:
            f.write(f"{val} \n")
        print("Tersimpan di log")
    except IOError:
        print(f"Gagal menulis log")
        pass

def lihatLog():
    try:
        with open('log.txt', 'r') as f:
            print(f.read())
    except FileNotFoundError:
        print("Gak nemu")
        pass

def show_menu():
    menu_pilihan = (
        (1, "Menambah user"),
        (2, "Menglist user"),
        (3, "Transfer dana"),
        (4, "Melihat log"),
        (-1, "Keluar"),
    )

    print("===== List Menu =====")
    for nomor, keterangan in menu_pilihan:
        print(f"{nomor} - {keterangan}")
    print("======================")




def menu():
    h = 0
    while h != -1:

        try:
            show_menu()
            h = int(input(f'Masukan Pilihan \n'))
        except ValueError :
            print("Masuk an pilihan dengan INT \n")
        except KeyboardInterrupt:
            print("Untuk keluar ketik '-1' \n")

        match h:
            case 1:
                tambahUser()
            case 2:
                listUser()
            case 3:
                transter()
            case 4:
                lihatLog()
            case -1:
                print("Terimakasih")
            case _:
                print("Pilihan tidak ditemukan")

menu()
