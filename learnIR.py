import broadlink
import time
import base64

# 🔧 Zadaj IP a MAC tvojej RM4C Mini
IP_ADDRESS = "192.168.5.175"
MAC_ADDRESS = bytes.fromhex("e870723f031b")  # ← MAC bez dvojbodiek, malé písmená

DEVICE_TYPE = 0x62bc  # RM4C Mini (typ z discover.py)

# 🔌 Pripojenie k zariadeniu
device = broadlink.gendevice(DEVICE_TYPE, (IP_ADDRESS, 80), MAC_ADDRESS)
device.auth()

print("▶️ Pripravený na učenie. Stlač tlačidlo na ovládači do 10 sekúnd...")
device.enter_learning()
time.sleep(10)

try:
    ir_packet = device.check_data()
    print("✅ IR kód zachytený!")
    print("HEX: ", ir_packet.hex())
    print("Base64: ", base64.b64encode(ir_packet).decode())
except:
    print("⚠️ Žiadny IR signál nezachytený.")
