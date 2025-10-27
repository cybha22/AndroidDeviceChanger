import subprocess
import random
import string
import sys

class AndroidDeviceChanger:
    def __init__(self, device_id=None):
        self.device_id = device_id
        self.adb_prefix = f"adb -s {device_id}" if device_id else "adb"
        
    def run_adb(self, command):
        full_cmd = f"{self.adb_prefix} {command}"
        try:
            result = subprocess.run(full_cmd, shell=True, capture_output=True, text=True)
            return result.stdout.strip(), result.stderr.strip()
        except Exception as e:
            return None, str(e)
    
    def check_root(self):
        stdout, stderr = self.run_adb("shell su -c 'id'")
        if stdout and "uid=0" in stdout:
            print("[✓] Root access confirmed")
            return True
        else:
            print("[✗] Root access not available")
            return False
    
    def verify_mac_address(self):
        print("\n[*] Verifikasi MAC Address saat ini...")
        
        stdout, _ = self.run_adb("shell su -c 'cat /sys/class/net/wlan0/address'")
        if stdout:
            print(f"    [sys] MAC: {stdout}")
        
        stdout, _ = self.run_adb("shell su -c 'getprop persist.wifi.mac.address'")
        if stdout:
            print(f"    [prop] persist.wifi.mac.address: {stdout}")
        
        stdout, _ = self.run_adb("shell su -c 'settings get global wifi_mac_address'")
        if stdout and stdout != 'null':
            print(f"    [settings] wifi_mac_address: {stdout}")
        
        stdout, _ = self.run_adb("shell su -c 'ip link show wlan0'")
        if stdout:
            for line in stdout.split('\n'):
                if 'link/ether' in line:
                    print(f"    [ip] {line.strip()}")
        
        return True
    
    def generate_imei(self):
        imei = ''.join([str(random.randint(0, 9)) for _ in range(14)])
        luhn_digit = self.calculate_luhn(imei)
        return imei + str(luhn_digit)
    
    def calculate_luhn(self, number):
        digits = [int(d) for d in number]
        checksum = 0
        for i, digit in enumerate(reversed(digits)):
            if i % 2 == 1:
                digit *= 2
                if digit > 9:
                    digit -= 9
            checksum += digit
        return (10 - (checksum % 10)) % 10
    
    def generate_mac(self):
        mac = [random.randint(0x00, 0xff) for _ in range(6)]
        mac[0] = (mac[0] & 0xfe) | 0x02
        return ':'.join([f'{x:02x}' for x in mac])
    
    def generate_android_id(self):
        return ''.join(random.choices(string.hexdigits.lower(), k=16))
    
    def generate_serial(self):
        return ''.join(random.choices(string.ascii_uppercase + string.digits, k=10))
    
    def generate_phone_number(self):
        prefixes = ['0811', '0812', '0813', '0821', '0822', '0823', '0851', '0852', '0853']
        return random.choice(prefixes) + ''.join([str(random.randint(0, 9)) for _ in range(7)])
    
    def generate_google_ad_id(self):
        return '-'.join([
            ''.join(random.choices(string.hexdigits.lower(), k=8)),
            ''.join(random.choices(string.hexdigits.lower(), k=4)),
            ''.join(random.choices(string.hexdigits.lower(), k=4)),
            ''.join(random.choices(string.hexdigits.lower(), k=4)),
            ''.join(random.choices(string.hexdigits.lower(), k=12))
        ])
    
    def generate_ssid(self):
        names = ['HOME', 'WIFI', 'NET', 'GUEST', 'ROUTER', 'MODEM']
        return f"{random.choice(names)}_{random.randint(1000, 9999)}"
    
    def generate_imsi(self):
        mcc = '510'
        mnc = random.choice(['10', '11', '21', '89'])
        msin = ''.join([str(random.randint(0, 9)) for _ in range(10)])
        return mcc + mnc + msin
    
    def get_random_device_info(self):
        devices = [
            {'brand': 'Samsung', 'manufacturer': 'samsung', 'model': 'SM-G973F', 'device': 'beyond1'},
            {'brand': 'Samsung', 'manufacturer': 'samsung', 'model': 'SM-A505F', 'device': 'a50'},
            {'brand': 'Xiaomi', 'manufacturer': 'Xiaomi', 'model': 'Redmi Note 8', 'device': 'ginkgo'},
            {'brand': 'OPPO', 'manufacturer': 'OPPO', 'model': 'CPH2185', 'device': 'OP4BA2'},
            {'brand': 'Vivo', 'manufacturer': 'vivo', 'model': 'V2026', 'device': 'PD2025'},
            {'brand': 'Realme', 'manufacturer': 'realme', 'model': 'RMX2020', 'device': 'RMX2020'},
        ]
        return random.choice(devices)
    
    def get_random_android_version(self):
        versions = [
            {'release': '10', 'sdk': '29', 'codename': 'Q'},
            {'release': '11', 'sdk': '30', 'codename': 'R'},
            {'release': '12', 'sdk': '31', 'codename': 'S'},
            {'release': '13', 'sdk': '33', 'codename': 'T'},
        ]
        return random.choice(versions)
    
    def get_random_cpu_abi(self):
        abis = [
            ('arm64-v8a', 'armeabi-v7a'),
            ('x86_64', 'x86'),
        ]
        return random.choice(abis)
    
    def change_imei(self):
        imei1 = self.generate_imei()
        imei2 = self.generate_imei()
        
        print(f"\n[*] Mengubah IMEI...")
        print(f"    IMEI 1: {imei1}")
        print(f"    IMEI 2: {imei2}")
        
        self.run_adb(f"shell su -c 'setprop persist.radio.imei {imei1}'")
        self.run_adb(f"shell su -c 'setprop persist.radio.imei2 {imei2}'")
        self.run_adb(f"shell su -c 'setprop gsm.device.imei0 {imei1}'")
        self.run_adb(f"shell su -c 'setprop gsm.device.imei1 {imei2}'")
        
        print("[✓] IMEI berhasil diubah")
    
    def change_android_id(self):
        android_id = self.generate_android_id()
        print(f"\n[*] Mengubah Android ID...")
        print(f"    Android ID: {android_id}")
        
        self.run_adb(f"shell su -c \"settings put secure android_id {android_id}\"")
        
        print("[✓] Android ID berhasil diubah")
    
    def change_wifi_mac(self):
        mac = self.generate_mac()
        print(f"\n[*] Mengubah Wi-Fi MAC...")
        print(f"    MAC: {mac}")
        
        self.run_adb(f"shell su -c 'svc wifi disable'")
        
        self.run_adb(f"shell su -c 'setprop persist.wifi.mac.address {mac}'")
        self.run_adb(f"shell su -c 'setprop wifi.interface.macaddress {mac}'")
        
        self.run_adb(f"shell su -c 'ifconfig wlan0 down'")
        stdout, _ = self.run_adb(f"shell su -c 'which busybox'")
        if stdout:
            self.run_adb(f"shell su -c 'busybox ifconfig wlan0 hw ether {mac}'")
        else:
            self.run_adb(f"shell su -c 'ip link set wlan0 address {mac}'")
        self.run_adb(f"shell su -c 'ifconfig wlan0 up'")
        
        self.run_adb(f"shell su -c 'settings put global wifi_mac_address {mac}'")
        
        mac_no_colon = mac.replace(':', '')
        self.run_adb(f"shell su -c 'echo {mac_no_colon} > /data/.nvmac.info'")
        self.run_adb(f"shell su -c 'chmod 644 /data/.nvmac.info'")
        
        self.run_adb(f"shell su -c 'svc wifi enable'")
        
        print("[✓] Wi-Fi MAC berhasil diubah")
        print(f"[!] MAC baru: {mac}")
    
    def change_serial_number(self):
        serial = self.generate_serial()
        print(f"\n[*] Mengubah Serial Number...")
        print(f"    Serial: {serial}")
        
        self.run_adb(f"shell su -c 'setprop ro.serialno {serial}'")
        self.run_adb(f"shell su -c 'setprop ro.boot.serialno {serial}'")
        
        print("[✓] Serial Number berhasil diubah")
    
    def change_bluetooth_mac(self):
        mac = self.generate_mac()
        mac_bt = mac.upper()
        print(f"\n[*] Mengubah Bluetooth MAC...")
        print(f"    BT MAC: {mac_bt}")
        
        self.run_adb(f"shell su -c 'setprop persist.bluetooth.btmacaddr {mac_bt}'")
        self.run_adb(f"shell su -c 'setprop ro.bt.bdaddr_path \"/data/misc/bluetooth/bdaddr\"'")
        
        mac_no_colon = mac_bt.replace(':', '')
        self.run_adb(f"shell su -c 'mkdir -p /data/misc/bluetooth'")
        self.run_adb(f"shell su -c 'echo {mac_bt} > /data/misc/bluetooth/bdaddr'")
        self.run_adb(f"shell su -c 'chmod 644 /data/misc/bluetooth/bdaddr'")
        
        self.run_adb(f"shell su -c 'setprop service.brcm.bt.bdaddr {mac_bt}'")
        
        print("[✓] Bluetooth MAC berhasil diubah")
    
    def change_google_ad_id(self):
        ad_id = self.generate_google_ad_id()
        print(f"\n[*] Mengubah Google Ad ID...")
        print(f"    Ad ID: {ad_id}")
        
        self.run_adb(f"shell su -c \"settings put secure advertising_id {ad_id}\"")
        
        print("[✓] Google Ad ID berhasil diubah")
    
    def change_wifi_ssid_bssid(self):
        ssid = self.generate_ssid()
        bssid = self.generate_mac()
        print(f"\n[*] Mengubah Wi-Fi SSID & BSSID...")
        print(f"    SSID: {ssid}")
        print(f"    BSSID: {bssid}")
        
        self.run_adb(f"shell su -c 'setprop wifi.interface.ssid {ssid}'")
        self.run_adb(f"shell su -c 'setprop wifi.interface.bssid {bssid}'")
        
        print("[✓] Wi-Fi SSID & BSSID berhasil diubah")
    
    def change_phone_number(self):
        phone = self.generate_phone_number()
        print(f"\n[*] Mengubah Nomor Telepon...")
        print(f"    Phone: {phone}")
        
        self.run_adb(f"shell su -c 'setprop gsm.sim.phone-number {phone}'")
        self.run_adb(f"shell su -c 'setprop gsm.sim.msisdn {phone}'")
        
        print("[✓] Nomor Telepon berhasil diubah")
    
    def change_imsi(self):
        imsi = self.generate_imsi()
        print(f"\n[*] Mengubah IMSI...")
        print(f"    IMSI: {imsi}")
        
        self.run_adb(f"shell su -c 'setprop gsm.sim.imsi {imsi}'")
        self.run_adb(f"shell su -c 'setprop persist.radio.imsi {imsi}'")
        
        print("[✓] IMSI berhasil diubah")
    
    def change_sim_info(self):
        operators = [
            {'name': 'TELKOMSEL', 'numeric': '51010'},
            {'name': 'INDOSAT', 'numeric': '51021'},
            {'name': 'XL', 'numeric': '51011'},
            {'name': 'SMARTFREN', 'numeric': '51009'},
        ]
        operator = random.choice(operators)
        
        print(f"\n[*] Mengubah Info SIM & Operator...")
        print(f"    Operator: {operator['name']}")
        print(f"    Numeric: {operator['numeric']}")
        
        self.run_adb(f"shell su -c 'setprop gsm.sim.state READY'")
        self.run_adb(f"shell su -c 'setprop gsm.operator.alpha {operator['name']}'")
        self.run_adb(f"shell su -c 'setprop gsm.operator.numeric {operator['numeric']}'")
        self.run_adb(f"shell su -c 'setprop gsm.sim.operator.alpha {operator['name']}'")
        self.run_adb(f"shell su -c 'setprop gsm.sim.operator.numeric {operator['numeric']}'")
        
        print("[✓] Info SIM & Operator berhasil diubah")
    
    def change_device_info(self):
        device_info = self.get_random_device_info()
        
        print(f"\n[*] Mengubah Info Perangkat...")
        print(f"    Brand: {device_info['brand']}")
        print(f"    Manufacturer: {device_info['manufacturer']}")
        print(f"    Model: {device_info['model']}")
        print(f"    Device: {device_info['device']}")
        
        self.run_adb(f"shell su -c 'setprop ro.product.brand {device_info['brand']}'")
        self.run_adb(f"shell su -c 'setprop ro.product.manufacturer {device_info['manufacturer']}'")
        self.run_adb(f"shell su -c 'setprop ro.product.model {device_info['model']}'")
        self.run_adb(f"shell su -c 'setprop ro.product.device {device_info['device']}'")
        self.run_adb(f"shell su -c 'setprop ro.product.name {device_info['device']}'")
        
        print("[✓] Info Perangkat berhasil diubah")
    
    def change_android_version(self):
        version = self.get_random_android_version()
        
        print(f"\n[*] Mengubah Versi Android...")
        print(f"    Release: {version['release']}")
        print(f"    SDK: {version['sdk']}")
        
        self.run_adb(f"shell su -c 'setprop ro.build.version.release {version['release']}'")
        self.run_adb(f"shell su -c 'setprop ro.build.version.sdk {version['sdk']}'")
        self.run_adb(f"shell su -c 'setprop ro.build.version.codename {version['codename']}'")
        
        print("[✓] Versi Android berhasil diubah")
    
    def change_cpu_abi(self):
        abi1, abi2 = self.get_random_cpu_abi()
        
        print(f"\n[*] Mengubah CPU ABI...")
        print(f"    ABI: {abi1}")
        print(f"    ABI2: {abi2}")
        
        self.run_adb(f"shell su -c 'setprop ro.product.cpu.abi {abi1}'")
        self.run_adb(f"shell su -c 'setprop ro.product.cpu.abi2 {abi2}'")
        
        print("[✓] CPU ABI berhasil diubah")
    
    def change_build_id(self):
        build_id = ''.join(random.choices(string.ascii_uppercase + string.digits, k=10))
        
        print(f"\n[*] Mengubah Build ID...")
        print(f"    Build ID: {build_id}")
        
        self.run_adb(f"shell su -c 'setprop ro.build.id {build_id}'")
        self.run_adb(f"shell su -c 'setprop ro.build.display.id {build_id}'")
        
        print("[✓] Build ID berhasil diubah")
    
    def change_resolution(self):
        resolutions = [
            (1080, 1920),
            (1080, 2340),
            (1080, 2400),
            (1440, 2960),
            (1440, 3200),
        ]
        width, height = random.choice(resolutions)
        
        print(f"\n[*] Mengubah Resolusi...")
        print(f"    Resolusi: {width}x{height}")
        
        self.run_adb(f"shell wm size {width}x{height}")
        
        print("[✓] Resolusi berhasil diubah")
    
    def reset_resolution(self):
        print(f"\n[*] Reset Resolusi ke default...")
        self.run_adb("shell wm size reset")
        print("[✓] Resolusi direset")
    
    def change_all(self):
        print("\n" + "="*60)
        print("  ANDROID DEVICE ID CHANGER - ROOT MODE")
        print("="*60)
        
        if not self.check_root():
            print("\n[!] Error: Perangkat tidak memiliki akses root!")
            sys.exit(1)
        
        print("\n[*] Memulai perubahan semua identitas perangkat...")
        
        self.change_imei()
        self.change_android_id()
        self.change_wifi_mac()
        self.change_serial_number()
        self.change_bluetooth_mac()
        self.change_google_ad_id()
        self.change_wifi_ssid_bssid()
        self.change_phone_number()
        self.change_imsi()
        self.change_sim_info()
        self.change_device_info()
        self.change_android_version()
        self.change_cpu_abi()
        self.change_build_id()
        self.change_resolution()
        
        print("\n" + "="*60)
        print("  SEMUA PERUBAHAN SELESAI!")
        print("="*60)
        
        self.verify_mac_address()
        
        print("\n[!] PENTING: Restart perangkat untuk menerapkan semua perubahan")
        print("[!] Jalankan: adb reboot")
        
    def reboot_device(self):
        print("\n[*] Melakukan reboot perangkat...")
        self.run_adb("reboot")
        print("[✓] Perangkat sedang restart...")

def main():
    print("\n" + "="*60)
    print("  ANDROID DEVICE ID CHANGER - ROOT MODE")
    print("="*60)
    
    result = subprocess.run("adb devices", shell=True, capture_output=True, text=True)
    devices = []
    for line in result.stdout.split('\n')[1:]:
        if 'device' in line and 'attached' not in line:
            device_id = line.split()[0]
            devices.append(device_id)
    
    if not devices:
        print("\n[!] Tidak ada perangkat yang terdeteksi!")
        print("[!] Pastikan:")
        print("    - ADB sudah terinstall")
        print("    - USB debugging aktif")
        print("    - Perangkat terhubung")
        sys.exit(1)
    
    print(f"\n[*] Ditemukan {len(devices)} perangkat:")
    for i, device in enumerate(devices, 1):
        print(f"    {i}. {device}")
    
    if len(devices) == 1:
        selected_device = devices[0]
        print(f"\n[*] Menggunakan perangkat: {selected_device}")
    else:
        try:
            choice = int(input(f"\n[?] Pilih perangkat (1-{len(devices)}): "))
            selected_device = devices[choice - 1]
        except (ValueError, IndexError):
            print("[!] Pilihan tidak valid!")
            sys.exit(1)
    
    changer = AndroidDeviceChanger(selected_device)
    
    print("\n[*] MENU:")
    print("    1. Ubah semua identitas (RECOMMENDED)")
    print("    2. Ubah IMEI")
    print("    3. Ubah Android ID")
    print("    4. Ubah Wi-Fi MAC")
    print("    5. Ubah Serial Number")
    print("    6. Ubah Bluetooth MAC")
    print("    7. Ubah Google Ad ID")
    print("    8. Ubah Info Perangkat")
    print("    9. Verifikasi MAC Address")
    print("    10. Reboot perangkat")
    print("    0. Keluar")
    
    try:
        choice = input("\n[?] Pilih menu: ").strip()
        
        if choice == '1':
            changer.change_all()
            reboot = input("\n[?] Reboot sekarang? (y/n): ").lower()
            if reboot == 'y':
                changer.reboot_device()
        elif choice == '2':
            changer.change_imei()
        elif choice == '3':
            changer.change_android_id()
        elif choice == '4':
            changer.change_wifi_mac()
        elif choice == '5':
            changer.change_serial_number()
        elif choice == '6':
            changer.change_bluetooth_mac()
        elif choice == '7':
            changer.change_google_ad_id()
        elif choice == '8':
            changer.change_device_info()
        elif choice == '9':
            changer.verify_mac_address()
        elif choice == '10':
            changer.reboot_device()
        elif choice == '0':
            print("\n[*] Keluar...")
            sys.exit(0)
        else:
            print("\n[!] Pilihan tidak valid!")
    
    except KeyboardInterrupt:
        print("\n\n[!] Dibatalkan oleh user")
        sys.exit(0)

if __name__ == "__main__":
    main()
