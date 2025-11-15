import time
from minecraft.networking.connection import Connection
from minecraft.networking.packets import clientbound

SERVER = "cheesynetwork.falixsrv.me"   # domain, NOT numeric IP
PORT = 25565
USERNAME = "QA_24/7"      # offline name
DELAY = 1                    # seconds before reconnect

def create_bot():
    print("Connecting to server...")

    conn = Connection(
        SERVER,
        PORT,
        username=USERNAME,
        auth_token=None  # offline mode, change for online mode
    )

    # When connected
    def handle_join_game(packet):
        print("Bot joined the server!")

    conn.register_packet_listener(handle_join_game, clientbound.play.JoinGamePacket)

    # When kicked
    def handle_disconnect(packet):
        print("Kicked/Disconnected:", packet.json_data)
        print(f"Reconnecting in {DELAY} seconds...")
        time.sleep(DELAY)
        create_bot()  # reconnect

    conn.register_packet_listener(handle_disconnect, clientbound.login.DisconnectPacket)
    conn.register_packet_listener(handle_disconnect, clientbound.play.DisconnectPacket)

    try:
        conn.connect()
        conn.connection_thread.join()
    except Exception as e:
        print("Connection error:", e)
        print(f"Retrying in {DELAY} seconds...")
        time.sleep(DELAY)
        create_bot()

# Start bot
create_bot()
