# main.py (ESP32 MicroPython)
import network, time
import usocket as socket
from machine import Pin

SSID = "FPTU_Library"
PASS = "12345678"

LED_PIN = 13          # đổi nếu cần
led = Pin(LED_PIN, Pin.OUT)

def set_led(on):
    led.value(1 if on else 0)

def wifi_connect():
    sta = network.WLAN(network.STA_IF)
    if not sta.active():
        sta.active(True)
    if not sta.isconnected():
        sta.connect(SSID, PASS)
        for _ in range(40):
            if sta.isconnected():
                break
            time.sleep(0.25)
    print("WiFi:", sta.ifconfig())
    return sta.isconnected()

def http_resp(conn, code=200, body="OK"):
    reason = "OK" if code == 200 else "ERR"
    hdrs = [
        "HTTP/1.1 %d %s" % (code, reason),
        "Content-Type: text/plain",
        "Access-Control-Allow-Origin: *",
        "Connection: close",
        "",
        body
    ]
    conn.send("\r\n".join(hdrs).encode())

def run():
    if not wifi_connect():
        return

    addr = socket.getaddrinfo("0.0.0.0", 8081)[0][-1]
    s = socket.socket()
    s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    s.bind(addr)
    s.listen(2)
    print("Listening on", addr)

    while True:
        conn, addr = s.accept()
        try:
            req = conn.recv(1024)
            if not req:
                conn.close()
                continue

            # Dòng request đầu tiên, ví dụ: "GET /?state=on HTTP/1.1"
            first_line = req.decode().split("\r\n", 1)[0]
            method, path, _ = first_line.split(" ", 2)

            # Xử lý GET
            if method == "GET" and path.startswith("/"):
                print("ok", path)

                if "state=on" in path:
                    set_led(True)
                    http_resp(conn, 200, "LED ON")
                elif "state=off" in path:
                    set_led(False)
                    http_resp(conn, 200, "LED OFF")
                else:
                    http_resp(conn, 400, "bad state")

            else:
                http_resp(conn, 404, "Not found")

        except Exception as e:
            print("Error:", e)
            try:
                http_resp(conn, 500, "Server error")
            except:
                pass
        finally:
            conn.close()

run()

