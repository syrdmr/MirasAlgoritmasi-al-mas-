def zümre1(çocuk_sayisi, eş):
    paylistesi = {}
    
    if eş.lower() == "h":
        eş_payı = 0.25
        print("Eşpayı",eş_payı)
        for i in range(1, çocuk_sayisi + 1):
            paylistesi[f"Çocuk {i}"] = {"payı": (1 - eş_payı) / çocuk_sayisi, "cocuk_payı": 0}
    else:
        for i in range(1, çocuk_sayisi + 1):
            paylistesi[f"Çocuk {i}"] = {"payı": 1 / çocuk_sayisi, "cocuk_payı": 0}

    çocuklar_kaldır = []
    paylar_silinecek = 0
    
    # ... (önceki kodlar)

    for çocuk, özellikler in paylistesi.items():
        soru = input(f"{çocuk} - Yaşıyormu? (e/h): ")
        if soru.lower() == "h":
            torun_sor = input(f"{çocuk} çocuğunun kaççocuğu var mı? (e/h): ")
            if torun_sor.lower() == "e":
                kaccocuk = int(input(f"{çocuk} çocuğunun kaç çocucğu var? "))
                if kaccocuk > 0:
                    çocuğun_mevcut_payı = özellikler["payı"]
                    torun_payı = çocuğun_mevcut_payı / kaccocuk
                    özellikler["cocuk_payı"] = kaccocuk
                    özellikler["cocuksayisi"] = kaccocuk  # Anahtarı ekleyin veya güncelleyin
                    özellikler["cocuk_payı"] = torun_payı
                else:
                    çocuklar_kaldır.append(çocuk)
                    paylar_silinecek += özellikler["payı"]
            elif torun_sor.lower() == "h":
                çocuklar_kaldır.append(çocuk)
                paylar_silinecek += özellikler["payı"]
        elif soru.lower() == "h":
            çocuklar_kaldır.append(çocuk)
            paylar_silinecek += özellikler["payı"]

# ... (devam eden kodlar)


    # Çocuk yaşamıyorsa ve torunu da yoksa, çocukların paylarını silinecek paylara eşit olarak dağıt
    if çocuklar_kaldır:
        pay_dağıtım_oranı = paylar_silinecek / len(çocuklar_kaldır)
        for çocuk in çocuklar_kaldır:
            paylistesi.pop(çocuk)
        
        # Kalan çocuklara eşit olarak payları dağıt
        kalan_çocuklar = list(paylistesi.keys())
        
        # Eğer kalan çocuk yoksa, zümre3 fonksiyonunu çağır
        if len(kalan_çocuklar) == 0:
            return zümre2()
        
        pay_ekleme_oranı = pay_dağıtım_oranı / len(kalan_çocuklar)
        for çocuk in kalan_çocuklar:
            paylistesi[çocuk]["payı"] += pay_ekleme_oranı
            
            if paylistesi[çocuk]["cocuk_payı"] > 0:
                paylistesi[çocuk]["cocuk_payı"] += pay_ekleme_oranı / paylistesi[çocuk]["cocuksayisi"]

    if çocuk_sayisi==0:
        return zümre2()
    else:
        return paylistesi

def zümre2():
    print("zümre 2 çalıştı")
    paylistesi = {}
    eş_ölü = input("mirasçinin Eşi ölmüş mü (e/h): ")
    if eş_ölü.lower() == "h":
        anne_ölü = input("Anne ölmüş mü (e/h): ")
        baba_ölü = input("Baba ölmüş mü (e/h): ")
        if anne_ölü.lower()=="h" and baba_ölü.lower()=="h":
            print("Eşin payı:",0.50)
            print("Anne'de Baba'da sağ öyleyse payları kendilerine kalır")
            pay_dağıtım_oranı=((1/2)/2)
            for i in range(1,3):
                paylistesi["Anne"] = {"payı": pay_dağıtım_oranı}
                paylistesi["Baba"] = {"payı": pay_dağıtım_oranı}
        elif anne_ölü.lower() == "e" and baba_ölü.lower() == "e":
            print("Eşin payı:",0.50)
            print("Anne-baba ölü varsa çocuklarına kalır (mirasçinin kardeşleri) yoksada zümre3 çalışcacak!")
            kardeş_sayisi = int(input("Kaç mirasçinin  kardeş sayisi giriniz: yoksa 0 gir  "))
            if kardeş_sayisi==0:
                return zümre3()
            else:
                pay_dağıtım_oranı = 1/2 / (kardeş_sayisi)  # 1/(kardeş_sayısı+1) her birine
                for i in range(1,kardeş_sayisi+1,1):
                    sağmı=input(f"kadeş{i} sağmı?: (e/h) ")
                    if sağmı.lower=="e":
                        paylistesi[f"Kardeş {i}"] = {"payı": pay_dağıtım_oranı}
                    elif sağmı.lower()=="h":
                        varmı=input(f"kadeş{i} çocuğu varmı ?: (e/h) ")
                        if varmı=="e":
                                kaç=int(input(f"kadeş{i} kaç çocuğu var ?: (e/h) "))
                                print("eşpayı:",0.50)
                                paylistesi[f"Kardeş {i}"] = {"payı": pay_dağıtım_oranı}
                                kardeşçocuğupay=pay_dağıtım_oranı/kaç
                                for i in range(1, kaç+ 1):
                                    paylistesi[f"çocuk {i}"] = {"payı": kardeşçocuğupay}
                        elif varmı.lower()=="h":
                            pay_dağıtım_oranı = 1/2 / (kardeş_sayisi-1)
                            for i in range(1,kardeş_sayisi+1,1):
                                paylistesi[f"Kardeş {i}"] = {"payı": pay_dağıtım_oranı}
        elif anne_ölü.lower() == "e" and baba_ölü.lower() == "h":
            # Eş sağ, anne ölü, baba sağ, 2 kardeş sağ
            print("Eşin payı:",50)
            print("Ölü annenin payı çocuklara geçer eşit bir şekilde!")
            çocuk_sayisi = int(input("Kaç çocuğunuz var: "))
            pay_dağıtım_oranı_baba = 0.25  # 1/2'si babaya
            pay_dağıtım_oranı_anne = (0.25 / çocuk_sayisi) if çocuk_sayisi > 0 else 0  # 1/4'ü anneye, her çocuğa
            for i in range(1, çocuk_sayisi + 1):
                paylistesi[f"Çocuk {i}"] = {"payı": pay_dağıtım_oranı_anne}
            paylistesi["Baba"] = {"payı": pay_dağıtım_oranı_baba}
        elif anne_ölü.lower() == "h" and baba_ölü.lower() == "e":
            print("Eşin payı:",50)
            print("Baba ölü ,ölü babanın payı çocuklarına geçer eşşit şekilde !")
            çocuk_sayisi = int(input("Kaç çocuğunuz var: "))
            pay_dağıtım_oranı_anne = (0.25 / çocuk_sayisi) if çocuk_sayisi > 0 else 0  # 1/2'si anneye, her çocuğa
            for i in range(1, çocuk_sayisi + 1):
                paylistesi[f"Çocuk {i}"] = {"payı": pay_dağıtım_oranı_anne}
            paylistesi["Anne"] = {"payı": 0.25}
        else:
            return zümre3()
        return paylistesi
    else:
        anne_ölü = input("Mirasçinin Annesi ölmüş mü (e/h): ")
        baba_ölü = input("Mirasçinin Babası ölmüş mü (e/h): ")
        if anne_ölü.lower()=="h" and baba_ölü.lower()=="h":
            pay_dağıtım_oranı=(1/2)
            print("Eş ölü")
            print("Anne -Baba sağ öyleyse kendi paylarını alırlar")
            for i in range(1,3):
                paylistesi["Anne"] = {"payı": pay_dağıtım_oranı}
                paylistesi["Baba"] = {"payı": pay_dağıtım_oranı}
        elif anne_ölü.lower() == "e" and baba_ölü.lower() == "e":
            # Eş ölü, anne ölü, baba ölü, miras kardeşlere pay edilir
            kardeş_sayisi = int(input("Mirasçinin kaç kardeşi  var: (yoksa 0 giriniz) "))
            print("Eş ve anne-baba ölü öyleyse anne babanın çocukları yani mirasçinin kardeşlerine eşşit olarak kalır")
            if kardeş_sayisi == 0:
                return zümre3()
            else:
                pay_dağıtım_oranı = 1 / kardeş_sayisi
                for i in range(1, kardeş_sayisi + 1):
                    sağmı = input(f"Kardeş {i} sağ mı?: (e/h) ")
                    if sağmı.lower() == "e":
                        paylistesi[f"Kardeş {i}"] = {"payı": pay_dağıtım_oranı}
                    elif sağmı.lower() == "h":
                        varmı = input(f"Kardeş {i} çocuğu var mı?: (e/h) ")
                        if varmı.lower() == "e":
                            kaç = int(input(f"Kardeş {i} kaç çocuğu var?: "))
                            if kaç > 0:
                                # Eğer ölen bir kardeşin çocuğu varsa, çocukları pay sözlüğüne eklenir
                                kardeşçocuğupay = pay_dağıtım_oranı / kaç
                                for j in range(1, kaç + 1):
                                    paylistesi[f"kardeş{i}-Çocuk {j}"] = {"payı": kardeşçocuğupay}
                                print("Kardeş ölü payı devredilecek çocuklarına")

                        elif varmı.lower() == "h":
                            # Eğer ölen bir kardeşin çocuğu yoksa, herhangi bir işlem yapılmaz
                            pay_dağıtım_oranı = 1 / (kardeş_sayisi - 1)
                            for j in range(1, kardeş_sayisi + 1):
                                paylistesi[f"Kardeş {j}"] = {"payı": pay_dağıtım_oranı}
        elif anne_ölü.lower() == "e" and baba_ölü.lower() == "h":
            print("Eş ve anne ölü miras yarısı baba kalan yarısı varsa annenin çocukları arasında bölüşülür! ")
            çocuk_sayisi = int(input("Kaç çocuğunuz var: "))
            pay_dağıtım_oranı_baba = 0.5  # 1/2'si babaya
            pay_dağıtım_oranı_anne = (0.5 / çocuk_sayisi) if çocuk_sayisi > 0 else 0  # 1/4'ü anneye, her çocuğa

            for i in range(1, çocuk_sayisi + 1):
                paylistesi[f"Çocuk {i}"] = {"payı": pay_dağıtım_oranı_anne, "torun_sayisi": 0, "torun_payı": 0}

            paylistesi["Baba"] = {"payı": pay_dağıtım_oranı_baba, "torun_sayisi": 0, "torun_payı": 0}
        elif anne_ölü.lower() == "h" and baba_ölü.lower() == "e":
            # Eş ölü, anne sağ, baba ölü, çocuklara ve anne'ye pay edilir
            çocuk_sayisi = int(input("Kaç çocuğunuz var: "))
            pay_dağıtım_oranı_anne = (0.5 / çocuk_sayisi) if çocuk_sayisi > 0 else 0  # 1/2'si anneye, her çocuğa

            for i in range(1, çocuk_sayisi + 1):
                paylistesi[f"Çocuk {i}"] = {"payı": pay_dağıtım_oranı_anne, "torun_sayisi": 0, "torun_payı": 0}

            paylistesi["Anne"] = {"payı": 0.5, "torun_sayisi": 0, "torun_payı": 0}
        elif anne_ölü.lower() == "h" and baba_ölü.lower() == "h":
            # Eş ölü, anne sağ, baba sağ, çocuklara, anne'ye ve eş'e pay edilir
            pay_dağıtım_oranı_anne = (0.50 )   # 1/4'ü anneye, her çocuğa
            pay_dağıtım_oranı_baba = (0.50 )   # 1/4'ü eşe, her çocuğa

            for i in range(1, çocuk_sayisi + 1):
                paylistesi[f"Çocuk {i}"] = {"payı": pay_dağıtım_oranı_anne, "torun_sayisi": 0, "torun_payı": 0}

            paylistesi["Anne"] = {"payı": 0.25, "torun_sayisi": 0, "torun_payı": 0}
            paylistesi["Eş"] = {"payı": 0.25, "torun_sayisi": 0, "torun_payı": 0}
        else:
            return zümre3()
    return paylistesi
def zümre3():
    print("Zümre3 Çalıştı !!")
    paylistesi = {}

    eş_var = input("mirasçinin Eşi yaşıyormu (e/h): ").lower() == "e"
    hayatta_olanlar = []

    if eş_var:
        # Eğer eş varsa, eşe 3/4'ünü ayır
        paylistesi["Eş"] = {"payı": 3/4}
        
        # Diğer hak sahiplerine yüzde 25'ini ayır
        diğer_hak_sahipleri = ["Anneanne", "Annebabası", "Babaanne", "Babababası"]  # İstediğiniz hak sahiplerini ekleyin
        for hak_sahibi in diğer_hak_sahipleri:
            soru = input(f"{hak_sahibi}, hayattamı (e/h): ")
            if soru.lower() == "e":
                hayatta_olanlar.append(hak_sahibi)
                paylistesi[hak_sahibi] = {"payı": 1/16}

            else:
                soru_cocuk = input(f"{hak_sahibi} çocuğu var mı (e/h): ")
                if soru_cocuk.lower() == "e":
                    torun_sayisi = int(input(f"{hak_sahibi} çocuğunun kaç çocuğu var: "))
                    çocuğun_mevcut_payı = 1/16
                    torun_payı = çocuğun_mevcut_payı / torun_sayisi
                    paylistesi[hak_sahibi] = {"payı": çocuğun_mevcut_payı, "çocuksayisi": torun_sayisi, "çocukpayı": torun_payı}
                elif soru.lower() == "h" and soru_cocuk == "h":
                    paylistesi[hak_sahibi] = {"payı": 0}

        if not hayatta_olanlar and eş_var:
            # Eğer hiçbiri yaşamıyorsa ve eş hayattaysa, eşe tamamını ayır
            print("Hiçbiri yaşamıyor ve eş hayattaysa, eş tüm mirası alacak.")
            paylistesi["Eş"] = {"payı": 1.0}
            return

    else:
        diğer_hak_sahipleri = ["Anneanne", "Annebabası", "Babaanne", "Babababası"]  # İstediğiniz hak sahiplerini ekleyin
        for hak_sahibi in diğer_hak_sahipleri:
            soru = input(f"{hak_sahibi}, hayattamı (e/h): ")
            if soru.lower() == "e":
                hayatta_olanlar.append(hak_sahibi)
                paylistesi[hak_sahibi] = {"payı": 1/4}

            else:
                soru_cocuk = input(f"{hak_sahibi} çocuğu var mı (e/h): ")
                if soru_cocuk.lower() == "e":
                    torun_sayisi = int(input(f"{hak_sahibi} çocuğunun kaç çocuğu var: "))
                    çocuğun_mevcut_payı = 1/4
                    torun_payı = çocuğun_mevcut_payı / torun_sayisi
                    paylistesi[hak_sahibi] = {"payı": çocuğun_mevcut_payı, "çocuksayisi": torun_sayisi, "çocukpayı": torun_payı}
                elif soru.lower() == "h" and soru_cocuk == "h":
                    paylistesi[hak_sahibi] = {"payı": 0}
    if not hayatta_olanlar and  not eş_var:
        print("\nBütün miras devlete kaldı"),
    else:
        print("Miras Payları:")
        for hak_sahibi, bilgiler in paylistesi.items():
            print(f"{hak_sahibi}: {bilgiler}")





çocuk_sayisi = int(input("Çocuk sayısını giriniz: "))
eş = input("Mirasçinin eşi ölmüş mü ? (e/h): ")

# Zümre hesaplamasını yap ve sonucu ekrana yazdır
print(zümre1(çocuk_sayisi,eş))



