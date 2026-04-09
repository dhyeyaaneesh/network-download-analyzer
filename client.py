import socket
import time
import matplotlib.pyplot as plt

HOST = "127.0.0.1"
PORT = 5000

filename = input("Enter file name: ")

speeds = []

for hour in range(24):

    print("\nDownload attempt", hour + 1)

    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.connect((HOST, PORT))

    client.send(filename.encode())

    filesize = int(client.recv(1024).decode())

    if filesize == 0:
        print("File not found on server")
        client.close()
        break

    start = time.time()

    with open("downloaded_" + filename, "wb") as f:
        received = 0

        while received < filesize:
            data = client.recv(1024)
            if not data:
                break
            f.write(data)
            received += len(data)

    end = time.time()

    download_time = end - start
    speed = filesize / download_time / 1024 
    speeds.append(speed)

    print("Download completed")
    print("Time:", round(download_time, 2), "seconds")
    print("Speed:", round(speed, 2), "KB/s")

    with open("log.txt", "a") as log:
        log.write(f"Hour {hour+1}: {round(speed,2)} KB/s\n")

    client.close()

    if hour < 23:
        print("Waiting for next scheduled download...\n")
        time.sleep(3600)

print("\n===== STATISTICS =====")
avg_speed = sum(speeds) / len(speeds)
max_speed = max(speeds)
min_speed = min(speeds)

print("Average Speed:", round(avg_speed, 2), "KB/s")
print("Maximum Speed:", round(max_speed, 2), "KB/s")
print("Minimum Speed:", round(min_speed, 2), "KB/s")

busiest_hour = speeds.index(min_speed) + 1
print("Busiest Hour (highest congestion): Hour", busiest_hour)

plt.plot(range(1, len(speeds)+1), speeds, marker='o')
plt.xlabel("Hour")
plt.ylabel("Speed (KB/s)")
plt.title("Network Throughput Pattern")
plt.grid()

plt.savefig("throughput_graph.png")

plt.show()
