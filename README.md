# 使用 Pulumi（Python）的迷你 AWS VPC 範例

本專案示範如何使用 **Pulumi（aws-python）** 建立一個
**最小但結構完整的 AWS VPC 架構**。


---

## 架構說明

```
Internet
   │
[ Public Subnet ]
   │  (HTTPS :443)
[ Web EC2 Instance ]
   │
[ Private Subnet ]
   │
[ DB EC2 Instance ]
```

### 架構特性

* 一個 VPC（CIDR：`10.0.0.0/16`）
* 一個對外的 Public Subnet
* 一個隔離的 Private Subnet
* Web 主機對外開放 **443（HTTPS）**
* DB 主機沒有 Public IP
* DB 僅允許來自 Web 主機的連線



---

## 專案初始化

```bash
pulumi login --local
pulumi stack init dev
pip3 install -r requirements.txt
```

---

## 本地驗證基礎架構（不需要 AWS）

```bash
pulumi preview
```






















