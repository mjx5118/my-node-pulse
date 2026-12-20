# NodePulse

> GitHub 节点自动聚合、延迟检测与失效服务器自动清理工作台（每日 03:00 自动更新）

## 快速入口

- **交互管理网页**：[https://mjx5118.github.io/my-node-pulse/](https://mjx5118.github.io/my-node-pulse/)
- **Base64 订阅链接（推荐导入客户端）**：`https://raw.githubusercontent.com/mjx5118/my-node-pulse/main/sub_base64.txt`
- **纯文本节点列表**：`https://raw.githubusercontent.com/mjx5118/my-node-pulse/main/nodes.txt`
- **状态 JSON**：`https://raw.githubusercontent.com/mjx5118/my-node-pulse/main/status.json`

## 最新状态

| 指标 | 数值 |
| :--- | :--- |
| 最后更新时间 | `2026-12-21 05:59:10 (UTC+8)` |
| 启用订阅源数 | 7 |
| 总抓取节点数 | 552 |
| 存活可用节点 | **234** |
| 已自动移除失效 | 318 |
| 平均 TCP 延迟 | 101 ms（阈值 `800 ms`） |

## 协议分布

| 协议 | 存活数量 |
| :--- | :--- |
| `SS` | 159 |
| `VLESS` | 44 |
| `VMESS` | 27 |
| `HYSTERIA2` | 3 |
| `TROJAN` | 1 |

## 延迟最低 Top 15

| # | 协议 | 服务器地址 | TCP 延迟 |
| :--- | :--- | :--- | :--- |
| 1 | `VLESS` | `104.18.32.1:443` | **6 ms** |
| 2 | `SS` | `66.163.123.20:19999` | **10 ms** |
| 3 | `VLESS` | `45.144.112.55:443` | **11 ms** |
| 4 | `VLESS` | `45.144.112.55:443` | **14 ms** |
| 5 | `VLESS` | `45.144.112.55:443` | **15 ms** |
| 6 | `VLESS` | `45.144.112.55:443` | **15 ms** |
| 7 | `SS` | `51.222.107.43:2083` | **19 ms** |
| 8 | `SS` | `66.163.123.20:19999` | **20 ms** |
| 9 | `SS` | `198.100.154.175:8080` | **24 ms** |
| 10 | `SS` | `198.100.154.175:8080` | **24 ms** |
| 11 | `SS` | `185.215.132.18:19999` | **24 ms** |
| 12 | `SS` | `207.210.125.9:19999` | **25 ms** |
| 13 | `SS` | `176.116.32.18:19999` | **27 ms** |
| 14 | `VMESS` | `38.110.1.246:18000` | **27 ms** |
| 15 | `VMESS` | `38.91.107.49:18000` | **28 ms** |

<details>
<summary>展开复制 Top 15 节点链接</summary>

```text
vless://80594c83-d684-48e5-a5fc-ee08fcba622c@104.18.32.1:443?security=tls&type=ws&path=%2Fvless-cf-ws&host=vless.kingdudu.top&packetEncoding=xudp&sni=vless.kingdudu.top&fp=chrome#JP%20VLESS-27%20%7C%20free-nodes
ss://YWVzLTI1Ni1nY206WlJwZ2FCZUd4dEVOSVhndmhwa1pCS3o5R25XUlMyZFljeDlPK2EyaXdOND0=@66.163.123.20:19999#%F0%9F%92%8E%DB%8C%DA%A9%D9%85%D8%A7%D9%87%D9%87%2060%20%D8%AA%D9%88%D9%85%D9%86%7C%40BaleNet_robot%F0%9F%92%8E
vless://d65cc14c-f53f-4fe2-b262-97856601319c@45.144.112.55:443?security=reality&encryption=none&pbk=e2RLf57Li_-MDZGE9ss1BWPgP54mqRb5PfXhW2jcVVg&headerType=none&type=tcp&flow=xtls-rprx-vision&sni=yahoo.com&sid=c39cc7310a#%F0%9F%87%A9%F0%9F%87%AA%F0%9D%99%8F%F0%9D%99%9A%F0%9D%99%A1%F0%9D%99%9A%F0%9D%99%9C%F0%9D%99%A7%F0%9D%99%96%F0%9D%99%A2%E2%AB%B8%40%F0%9D%99%AB%F0%9D%9F%AE%F0%9D%99%A7%F0%9D%99%96%F0%9D%99%AE%F0%9D%99%89%F0%9D%99%82_%F0%9D%99%88%F0%9D%99%96%F0%9D%99%A9%F0%9D%99%A8%F0%9D%99%AA%F0%9D%99%A7%F0%9D%99%9E
vless://d65cc14c-f53f-4fe2-b262-97856601319c@45.144.112.55:443?security=reality&encryption=none&pbk=e2RLf57Li_-MDZGE9ss1BWPgP54mqRb5PfXhW2jcVVg&host=%2F%3FTELEGRAM---MARAMBASHI---MARAMBASHI---MARAMBASHI---MARAMBASHI&headerType=none&type=tcp&flow=xtls-rprx-vision&sni=yahoo.com&sid=c39cc7310a#Tel%40V2rayng_Fast%20%F0%9F%87%AE%F0%9F%87%B9
vless://d65cc14c-f53f-4fe2-b262-97856601319c@45.144.112.55:443?encryption=none&flow=xtls-rprx-vision&fp=&pbk=e2RLf57Li_-MDZGE9ss1BWPgP54mqRb5PfXhW2jcVVg&security=reality&sid=c39cc7310a&sni=yahoo.com&type=tcp#%F0%9F%8E%8395@oneclickvpnkeys
vless://d65cc14c-f53f-4fe2-b262-97856601319c@45.144.112.55:443?security=reality&encryption=none&pbk=e2RLf57Li_-MDZGE9ss1BWPgP54mqRb5PfXhW2jcVVg&headerType=none&fp=firefox&type=tcp&flow=xtls-rprx-vision&sni=yahoo.com&sid=c39cc7310a#[151308]
ss://MjAyMi1ibGFrZTMtYWVzLTI1Ni1nY206Y09pQyszSmhBWE13ZEdWNWV4bnJNU29ySlUwUmw1cWxMQ2JDQXVEbFdZND06SFdGRkpOMTlKa3ZiVEtvLzc5QWZuYlJCSzl1SFVVYUZOWkp5TGpFb0pHcz0=@51.222.107.43:2083#@Tarkshodeh 🇺🇲
ss://YWVzLTI1Ni1nY206WlJwZ2FCZUd4dEVOSVhndmhwa1pCS3o5R25XUlMyZFljeDlPK2EyaXdOND0@66.163.123.20:19999#%DA%A9%D8%A7%D9%86%D8%A7%D9%84%20%D8%AA%D9%84%DA%AF%D8%B1%D8%A7%D9%85%DB%8C%20%D9%85%D8%A7%20%F0%9D%99%AB%F0%9D%9F%AE%F0%9D%99%A7%F0%9D%99%96%F0%9D%99%AE%F0%9D%99%89%F0%9D%99%82_%F0%9D%99%88%F0%9D%99%96%F0%9D%99%A9%F0%9D%99%A8%F0%9D%99%AA%F0%9D%99%A7%F0%9D%99%9E%40
ss://Y2hhY2hhMjAtaWV0Zi1wb2x5MTMwNTo5ZHRrc3hoeWRqYmprZzB3@198.100.154.175:8080# ⚜️𝗝𝗼𝗶𝗻 ➠[Telegram:tik7net_vpn]
ss://Y2hhY2hhMjAtaWV0Zi1wb2x5MTMwNTo5ZHRrc3hoeWRqYmprZzB3@198.100.154.175:8080#@ghand_sheken
ss://YWVzLTI1Ni1nY206WlJwZ2FCZUd4dEVOSVhndmhwa1pCS3o5R25XUlMyZFljeDlPK2EyaXdOND0%3D@185.215.132.18:19999#%D8%B3%D8%B1%D9%88%D8%B1%20%D8%B1%D8%A7%DB%8C%DA%AF%D8%A7%D9%86%20%D9%88%20%D9%BE%D8%B1%D8%B3%D8%B1%D8%B9%D8%AA%3A%20v2rayvpno%40
ss://YWVzLTI1Ni1nY206WlJwZ2FCZUd4dEVOSVhndmhwa1pCS3o5R25XUlMyZFljeDlPK2EyaXdOND0@207.210.125.9:19999#%DA%A9%D8%A7%D9%86%D8%A7%D9%84%20%D8%AA%D9%84%DA%AF%D8%B1%D8%A7%D9%85%DB%8C%20%D9%85%D8%A7%20%F0%9D%99%AB%F0%9D%9F%AE%F0%9D%99%A7%F0%9D%99%96%F0%9D%99%AE%F0%9D%99%89%F0%9D%99%82_%F0%9D%99%88%F0%9D%99%96%F0%9D%99%A9%F0%9D%99%A8%F0%9D%99%AA%F0%9D%99%A7%F0%9D%99%9E%40
ss://YWVzLTI1Ni1nY206WlJwZ2FCZUd4dEVOSVhndmhwa1pCS3o5R25XUlMyZFljeDlPK2EyaXdOND0@176.116.32.18:19999#%40proxy_kafee
vmess://eyJhZGQiOiIzOC4xMTAuMS4yNDYiLCJhaWQiOiIwIiwiYWxwbiI6IiIsImZwIjoiIiwiaG9zdCI6IjM4LjExMC4xLjI0NiIsImlkIjoiZjhjOGRjM2QtMGQzNy00NmIwLThiMzQtYTcyMzI4ODJmY2ZlIiwiaW5zZWN1cmUiOiIwIiwibmV0IjoidGNwIiwicGF0aCI6IiIsInBjcyI6IiIsInBvcnQiOiIxODAwMCIsInBzIjoiQEZhcmF6VjJyYXkgIiwic2N5IjoiYXV0byIsInNuaSI6IjM4LjExMC4xLjI0NiIsInRscyI6IiIsInR5cGUiOiJub25lIiwidiI6IjIiLCJ2Y24iOiIifQ==
vmess://eyJhZGQiOiIzOC45MS4xMDcuNDkiLCJhaWQiOiIwIiwiYWxwbiI6IiIsImZwIjoiIiwiaG9zdCI6IiIsImlkIjoiZjhjOGRjM2QtMGQzNy00NmIwLThiMzQtYTcyMzI4ODJmY2ZlIiwiaW5zZWN1cmUiOiIwIiwibmV0IjoidGNwIiwicGF0aCI6Ii8iLCJwY3MiOiIiLCJwb3J0IjoiMTgwMDAiLCJwcyI6IkBGYXJhelYycmF5ICIsInNjeSI6ImF1dG8iLCJzbmkiOiIiLCJ0bHMiOiJub25lIiwidHlwZSI6Im5vbmUiLCJ2IjoiMiIsInZjbiI6IiJ9
```

</details>
