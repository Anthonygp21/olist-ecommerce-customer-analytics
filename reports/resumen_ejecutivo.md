# Executive Summary — The Hidden Cost of Delivery Delays

**Company analyzed:** Olist, Brazilian e-commerce marketplace.
**Data:** 96,470 orders delivered between September 2016 and October 2018.
**Source:** [Brazilian E-Commerce Public Dataset by Olist](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce) · License CC BY-NC-SA 4.0.

## The problem

Olist relies on customer reviews to sustain its reputation as a marketplace. **6.6% of orders
are delivered after the promised date**. This analysis quantifies the damage that delay causes,
identifies where it originates, and estimates the money involved.

## Findings

### 1. A delay destroys customer satisfaction

The average rating drops from **4.29 stars** on on-time orders to **2.27** on late orders.
Negative reviews (1-2 stars) jump from **9.3% to 62.4%** — almost **7x more**.

The relationship is dose-response: the longer the delay, the worse the rating:

| Delivery bucket | Rating | Orders |
|---|---|---|
| Very early | 4.32 ⭐ | 61,884 |
| Early | 4.23 ⭐ | 20,128 |
| On time | 4.04 ⭐ | 7,932 |
| 1-5 days late | 2.99 ⭐ | 2,729 |
| 6-10 days late | 1.77 ⭐ | 1,642 |
| 11-30 days late | 1.65 ⭐ | 1,708 |

![Delay impact](figuras/01_impacto_retraso.png)

### 2. The bottleneck is shipping, not payment

Breaking down the delivery cycle into its three stages makes the source of the problem clear:

| Stage | On time | Delayed | Factor |
|---|---|---|---|
| Payment approval | 0.3 days | 0.3 days | no difference |
| Seller dispatch | 2.1 days | 5.1 days | 2.4x |
| **Shipping** | **7.5 days** | **27.4 days** | **3.7x** |
| Total | 10.5 days | 33.5 days | 3.2x |

Payment approval is identical in both groups: the problem is **not in the purchase process**.
Shipping accounts for most of the deviation.

![Delay origin](figuras/03_origen_retraso.png)

### 3. The problem is geographically concentrated

The worst-performing states are in the Northeast, but the most actionable finding is in the
Southeast:

| State | Region | % late | Orders | Rating |
|---|---|---|---|---|
| Maranhão (MA) | Northeast | 17.4% | 717 | 3.83 |
| Ceará (CE) | Northeast | 13.8% | 1,279 | 3.94 |
| Bahia (BA) | Northeast | 12.2% | 3,256 | 3.93 |
| **Rio de Janeiro (RJ)** | Southeast | **12.1%** | **12,350** | 3.96 |

**Rio de Janeiro is the biggest opportunity**: it concentrates a high order volume (12,350) with
a delay rate comparable to remote states, despite being a well-connected urban hub. The delay
there isn't explained by distance, but by operations.

### 4. Nearly R$ 2 million is tied to dissatisfied customers

| Year | Orders with negative review | Associated revenue | % of revenue |
|---|---|---|---|
| 2017 | 5,212 | R$ 830,762 | 13.9% |
| 2018 | 7,006 | R$ 1,128,175 | 15.6% |

The relative weight **grew** year over year, a sign the problem is worsening.

### 5. The delivery promise is conservative — and it should stay that way

On average, ~23 days are promised and delivery happens in ~10.5. That buffer is precisely what
keeps satisfaction high: "very early" orders are the most numerous and the best rated.

## Recommendations

1. **Audit the logistics operation in Rio de Janeiro.** High volume and a high delay rate with no
   obvious geographic cause: this is where an improvement pays off the most.
2. **Renegotiate or diversify carriers in the Northeast** (Maranhão, Ceará, Bahia), where the
   worst on-time rates are concentrated.
3. **Incentivize faster seller dispatch.** Preparation time doubles on late orders; bonuses or
   penalties tied to dispatch time would target that stage directly.
4. **Don't shorten the delivery promise.** Delivering earlier than promised is the most common
   and best-rated outcome; reducing the promised window would increase delay risk.

## Methodology and analytical note

Six of the dataset's nine tables were joined (orders, customers, items, payments, reviews,
products, sellers) at the order level, restricting the analysis to orders with `delivered`
status and a recorded delivery date. Derived variables were built: days late versus the promised
date, and a breakdown of the cycle into approval, dispatch, and shipping. Data was loaded into
SQLite with a star schema and analyzed with SQL and Python.

**Why no RFM / retention analysis was done:** only **3.1%** of customers (`customer_unique_id`)
make more than one purchase in the period. With that repurchase rate, an RFM segmentation or
cohort analysis would produce unreliable conclusions. An operational analysis was chosen instead,
since that's what the data actually supports.

---

*Data: Brazilian E-Commerce Public Dataset by Olist, license CC BY-NC-SA 4.0. Educational and
portfolio use.*
