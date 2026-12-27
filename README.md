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
| 最后更新时间 | `2026-12-28 03:07:45 (UTC+8)` |
| 启用订阅源数 | 6 |
| 总抓取节点数 | 547 |
| 存活可用节点 | **182** |
| 已自动移除失效 | 365 |
| 平均 TCP 延迟 | 141 ms（阈值 `800 ms`） |

## 协议分布

| 协议 | 存活数量 |
| :--- | :--- |
| `SS` | 139 |
| `VLESS` | 29 |
| `VMESS` | 11 |
| `HYSTERIA2` | 2 |
| `TROJAN` | 1 |

## 延迟最低 Top 15

| # | 协议 | 服务器地址 | TCP 延迟 |
| :--- | :--- | :--- | :--- |
| 1 | `VLESS` | `104.18.32.1:443` | **6 ms** |
| 2 | `VLESS` | `107.172.214.195:443` | **38 ms** |
| 3 | `SS` | `38.68.134.29:19999` | **43 ms** |
| 4 | `SS` | `139.64.165.238:19999` | **44 ms** |
| 5 | `SS` | `67.220.73.178:19999` | **48 ms** |
| 6 | `VMESS` | `162.251.61.46:1270` | **48 ms** |
| 7 | `SS` | `216.106.178.79:19999` | **49 ms** |
| 8 | `SS` | `216.106.178.234:19999` | **49 ms** |
| 9 | `SS` | `216.106.178.233:19999` | **50 ms** |
| 10 | `SS` | `216.106.178.242:19999` | **50 ms** |
| 11 | `SS` | `216.106.178.211:19999` | **52 ms** |
| 12 | `SS` | `67.219.151.70:19999` | **54 ms** |
| 13 | `SS` | `67.220.71.53:19999` | **57 ms** |
| 14 | `SS` | `140.150.199.26:19999` | **57 ms** |
| 15 | `SS` | `67.220.71.124:19999` | **57 ms** |

<details>
<summary>展开复制 Top 15 节点链接</summary>

```text
vless://80594c83-d684-48e5-a5fc-ee08fcba622c@104.18.32.1:443?security=tls&type=ws&path=%2Fvless-cf-ws&host=vless.kingdudu.top&packetEncoding=xudp&sni=vless.kingdudu.top&fp=chrome#JP%20VLESS-27%20%7C%20free-nodes
vless://2af77824-f83d-4f50-9dd0-560bb6e7cd45@107.172.214.195:443?encryption=none&flow=xtls-rprx-vision&security=reality&sni=academy.nvidia.com&fp=firefox&pbk=jK8yu9AMtNQ4J_uKE1inAzJr6V5J4GNK3sAN6nZBbUo&type=tcp&headerType=none&host=academy.nvidia.com&path=%2F#US%20VLESS-58%20%7C%20free-nodes
ss://YWVzLTI1Ni1nY206WlJwZ2FCZUd4dEVOSVhndmhwa1pCS3o5R25XUlMyZFljeDlPK2EyaXdOND0=@38.68.134.29:19999#%F0%9F%8C%9F%20%40MTproxy22_v2ray
ss://YWVzLTI1Ni1nY206WlJwZ2FCZUd4dEVOSVhndmhwa1pCS3o5R25XUlMyZFljeDlPK2EyaXdOND0=@139.64.165.238:19999#United States 🇺🇸
ss://YWVzLTI1Ni1nY206WlJwZ2FCZUd4dEVOSVhndmhwa1pCS3o5R25XUlMyZFljeDlPK2EyaXdOND0@67.220.73.178:19999#%40ghand_sheken
vmess://eyJhZGQiOiIxNjIuMjUxLjYxLjQ2IiwiYWlkIjoiMCIsImFscG4iOiIiLCJmcCI6IiIsImhvc3QiOiIiLCJpZCI6IjVjMDQwZjFkLTQ1ZGItNDNiZC04ZDQ2LWU0OTUwZTQzMzczNSIsImluc2VjdXJlIjoiMCIsIm5ldCI6InRjcCIsInBhdGgiOiIiLCJwb3J0IjoiMTI3MCIsInBzIjoi8J+HuvCfh7hVU18xX0Bwcm94eV9rYWZlZSIsInNjeSI6ImF1dG8iLCJzbmkiOiJ4bWZobHB5LmNvbSIsInRscyI6InRscyIsInR5cGUiOiJub25lIiwidiI6IjIifQ==
ss://YWVzLTI1Ni1nY206WlJwZ2FCZUd4dEVOSVhndmhwa1pCS3o5R25XUlMyZFljeDlPK2EyaXdOND0@216.106.178.79:19999#%F0%9F%94%B0%20%40prrofile_purple%20%28%D8%AA%D9%84%DA%AF%D8%B1%D8%A7%D9%85%29
ss://YWVzLTI1Ni1nY206WlJwZ2FCZUd4dEVOSVhndmhwa1pCS3o5R25XUlMyZFljeDlPK2EyaXdOND0@216.106.178.234:19999#%F0%9F%92%8E%DB%8C%DA%A9%D9%85%D8%A7%D9%87%D9%87%2060%20%D8%AA%D9%88%D9%85%D9%86%7C%40BaleNet_robot%F0%9F%92%8E
ss://YWVzLTI1Ni1nY206WlJwZ2FCZUd4dEVOSVhndmhwa1pCS3o5R25XUlMyZFljeDlPK2EyaXdOND0@216.106.178.233:19999#%F0%9F%94%B0%20%40prrofile_purple%20%28%D8%AA%D9%84%DA%AF%D8%B1%D8%A7%D9%85%29
ss://YWVzLTI1Ni1nY206WlJwZ2FCZUd4dEVOSVhndmhwa1pCS3o5R25XUlMyZFljeDlPK2EyaXdOND0%3D@216.106.178.242:19999#%E2%9C%85%40vmessprotocol
ss://YWVzLTI1Ni1nY206WlJwZ2FCZUd4dEVOSVhndmhwa1pCS3o5R25XUlMyZFljeDlPK2EyaXdOND0@216.106.178.211:19999#%E2%9C%85%40vmessprotocol
ss://YWVzLTI1Ni1nY206WlJwZ2FCZUd4dEVOSVhndmhwa1pCS3o5R25XUlMyZFljeDlPK2EyaXdOND0@67.219.151.70:19999#%D8%A7%DA%AF%D9%87%20%D9%85%DB%8C%D8%AE%D9%88%D8%A7%DB%8C%20%D9%82%D8%B7%D8%B9%20%D9%86%D8%B4%DB%8C%20%D8%AC%D9%88%DB%8C%D9%86%20%D8%B4%D9%88%20%3A%20%40farsiproxy
ss://YWVzLTI1Ni1nY206WlJwZ2FCZUd4dEVOSVhndmhwa1pCS3o5R25XUlMyZFljeDlPK2EyaXdOND0=@67.220.71.53:19999#%F0%9F%8C%9F%20%40MTproxy22_v2ray
ss://YWVzLTI1Ni1nY206WlJwZ2FCZUd4dEVOSVhndmhwa1pCS3o5R25XUlMyZFljeDlPK2EyaXdOND0@140.150.199.26:19999#%F0%9F%94%B0%20%40prrofile_purple%20%28%D8%AA%D9%84%DA%AF%D8%B1%D8%A7%D9%85%29
ss://YWVzLTI1Ni1nY206WlJwZ2FCZUd4dEVOSVhndmhwa1pCS3o5R25XUlMyZFljeDlPK2EyaXdOND0=@67.220.71.124:19999#%F0%9F%8C%9F%20%40MTproxy22_v2ray
```

</details>
