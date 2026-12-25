# TOMMY (beta)

## Configure the Add-on

After installation, configure ports if needed:

1. Go to the **Configuration** tab
2. Adjust ports if they conflict with your setup:

| Port              | Default | Purpose                                      |
| ----------------- | ------- | -------------------------------------------- |
| dashboard         | 8089    | Web dashboard                                |
| file_server_http  | 8090    | Flasher images and ESPHome library           |
| file_server_https | 8091    | Over the air updates                         |
| mqtt              | 1886    | Built-in MQTT broker                         |
| udp_relay         | 8547    | Device communication                         |

If you open the dashboard on port 8089 through your own reverse proxy and it changes the host name, add the address you open it on (for example `https://tommy.example.com`) under **Allowed origins**.

For complete installation instructions and additional configuration options, visit the official documentation:

**[TOMMY Documentation](https://www.tommysense.com/docs)**
