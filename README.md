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
| 最后更新时间 | `2026-12-28 06:41:57 (UTC+8)` |
| 启用订阅源数 | 6 |
| 总抓取节点数 | 543 |
| 存活可用节点 | **203** |
| 已自动移除失效 | 340 |
| 平均 TCP 延迟 | 125 ms（阈值 `800 ms`） |

## 协议分布

| 协议 | 存活数量 |
| :--- | :--- |
| `SS` | 159 |
| `VLESS` | 28 |
| `VMESS` | 11 |
| `HYSTERIA2` | 3 |
| `TROJAN` | 2 |

## 延迟最低 Top 15

| # | 协议 | 服务器地址 | TCP 延迟 |
| :--- | :--- | :--- | :--- |
| 1 | `VLESS` | `104.18.32.1:443` | **6 ms** |
| 2 | `SS` | `216.106.178.79:19999` | **9 ms** |
| 3 | `SS` | `69.30.254.115:19999` | **14 ms** |
| 4 | `SS` | `140.150.199.42:19999` | **16 ms** |
| 5 | `SS` | `109.104.152.164:19999` | **16 ms** |
| 6 | `SS` | `216.106.178.233:19999` | **17 ms** |
| 7 | `SS` | `109.104.152.86:19999` | **17 ms** |
| 8 | `SS` | `140.150.199.26:19999` | **18 ms** |
| 9 | `SS` | `68.233.42.146:19999` | **20 ms** |
| 10 | `SS` | `67.220.73.178:19999` | **21 ms** |
| 11 | `SS` | `216.106.178.242:19999` | **22 ms** |
| 12 | `SS` | `216.106.178.234:19999` | **22 ms** |
| 13 | `SS` | `216.106.178.211:19999` | **22 ms** |
| 14 | `SS` | `216.106.178.242:19999` | **26 ms** |
| 15 | `SS` | `38.86.135.116:19999` | **26 ms** |

<details>
<summary>展开复制 Top 15 节点链接</summary>

```text
vless://80594c83-d684-48e5-a5fc-ee08fcba622c@104.18.32.1:443?security=tls&type=ws&path=%2Fvless-cf-ws&host=vless.kingdudu.top&packetEncoding=xudp&sni=vless.kingdudu.top&fp=chrome#JP%20VLESS-27%20%7C%20free-nodes
ss://YWVzLTI1Ni1nY206WlJwZ2FCZUd4dEVOSVhndmhwa1pCS3o5R25XUlMyZFljeDlPK2EyaXdOND0@216.106.178.79:19999#%F0%9F%94%B0%20%40prrofile_purple%20%28%D8%AA%D9%84%DA%AF%D8%B1%D8%A7%D9%85%29
ss://YWVzLTI1Ni1nY206WlJwZ2FCZUd4dEVOSVhndmhwa1pCS3o5R25XUlMyZFljeDlPK2EyaXdOND0@69.30.254.115:19999#%40ghand_sheken
ss://YWVzLTI1Ni1nY206WlJwZ2FCZUd4dEVOSVhndmhwa1pCS3o5R25XUlMyZFljeDlPK2EyaXdOND0@140.150.199.42:19999#%F0%9F%A4%96%40BaleNet_robot%7C%20%D8%AA%D8%B3%D8%AA%20%D8%B1%D8%A7%DB%8C%DA%AF%D8%A7%D9%86%20%D8%A7%D8%B2%20%D8%B1%D8%A8%D8%A7%D8%AA%F0%9F%A4%96
ss://YWVzLTI1Ni1nY206WlJwZ2FCZUd4dEVOSVhndmhwa1pCS3o5R25XUlMyZFljeDlPK2EyaXdOND0@109.104.152.164:19999?udp=1#United States 🇺🇸
ss://YWVzLTI1Ni1nY206WlJwZ2FCZUd4dEVOSVhndmhwa1pCS3o5R25XUlMyZFljeDlPK2EyaXdOND0@216.106.178.233:19999#%F0%9F%94%B0%20%40prrofile_purple%20%28%D8%AA%D9%84%DA%AF%D8%B1%D8%A7%D9%85%29
ss://YWVzLTI1Ni1nY206WlJwZ2FCZUd4dEVOSVhndmhwa1pCS3o5R25XUlMyZFljeDlPK2EyaXdOND0@109.104.152.86:19999#%F0%9F%94%B0%20%40prrofile_purple%20%28%D8%AA%D9%84%DA%AF%D8%B1%D8%A7%D9%85%29
ss://YWVzLTI1Ni1nY206WlJwZ2FCZUd4dEVOSVhndmhwa1pCS3o5R25XUlMyZFljeDlPK2EyaXdOND0@140.150.199.26:19999#%F0%9F%94%B0%20%40prrofile_purple%20%28%D8%AA%D9%84%DA%AF%D8%B1%D8%A7%D9%85%29
ss://YWVzLTI1Ni1nY206WlJwZ2FCZUd4dEVOSVhndmhwa1pCS3o5R25XUlMyZFljeDlPK2EyaXdOND0=@68.233.42.146:19999#United States 🇺🇸
ss://YWVzLTI1Ni1nY206WlJwZ2FCZUd4dEVOSVhndmhwa1pCS3o5R25XUlMyZFljeDlPK2EyaXdOND0@67.220.73.178:19999#%40ghand_sheken
ss://YWVzLTI1Ni1nY206WlJwZ2FCZUd4dEVOSVhndmhwa1pCS3o5R25XUlMyZFljeDlPK2EyaXdOND0%3D@216.106.178.242:19999#%E2%9C%85%40vmessprotocol
ss://YWVzLTI1Ni1nY206WlJwZ2FCZUd4dEVOSVhndmhwa1pCS3o5R25XUlMyZFljeDlPK2EyaXdOND0@216.106.178.234:19999#%F0%9F%92%8E%DB%8C%DA%A9%D9%85%D8%A7%D9%87%D9%87%2060%20%D8%AA%D9%88%D9%85%D9%86%7C%40BaleNet_robot%F0%9F%92%8E
ss://YWVzLTI1Ni1nY206WlJwZ2FCZUd4dEVOSVhndmhwa1pCS3o5R25XUlMyZFljeDlPK2EyaXdOND0@216.106.178.211:19999#%E2%9C%85%40vmessprotocol
ss://YWVzLTI1Ni1nY206WlJwZ2FCZUd4dEVOSVhndmhwa1pCS3o5R25XUlMyZFljeDlPK2EyaXdOND0@216.106.178.242:19999?#Channel%20%3A%20%40Daily_Configs
ss://YWVzLTI1Ni1nY206WlJwZ2FCZUd4dEVOSVhndmhwa1pCS3o5R25XUlMyZFljeDlPK2EyaXdOND0@38.86.135.116:19999#%E2%9C%85%40vmessprotocol
```

</details>
