import sqlite3,json
con=sqlite3.connect('file:/home/claude/exp/hard/data/std.db?mode=ro',uri=True)
FX="(CASE {c} WHEN 'USD' THEN 1.0 WHEN 'KRW' THEN 1/1350.0 WHEN 'JPY' THEN 1/150.0 WHEN 'CNY' THEN 1/7.2 WHEN 'EUR' THEN 1.08 END)"
f=lambda c: FX.format(c=c)
q=lambda s: con.execute(s).fetchall()
v=lambda s: q(s)[0][0]
NC="o.order_status_code<>'CANCELLED'"
G={}
osum=lambda where: v(f"select sum(cast(o.total_net_amount as real)*{f('o.currency_code')}) from sales_order o join customer c using(customer_id) where {NC} and {where}")
r=q(f"select c.country_code, sum(cast(o.total_net_amount as real)*{f('o.currency_code')}) s from sales_order o join customer c using(customer_id) where {NC} and substr(o.order_date,1,4)='2025' group by 1 order by s desc"); G['H01']=r[1][0]; G['_H01']=r[:3]
G['H02']=round(100*osum("substr(o.order_date,1,4)='2025' and c.customer_segment_code='ENT'")/osum("substr(o.order_date,1,4)='2025'"),1)
G['H03']=round(100*(osum("substr(o.order_date,1,4)='2025'")/osum("substr(o.order_date,1,4)='2024'")-1),1)
G['H04']=round(100*(osum("o.order_date between '2025-10-01' and '2025-12-31' and c.customer_segment_code='SMB'")/osum("o.order_date between '2024-10-01' and '2024-12-31' and c.customer_segment_code='SMB'")-1),1)
isum=lambda where: v(f"select sum(cast(i.net_amount as real)*{f('o.currency_code')}) from sales_order_item i join sales_order o using(sales_order_id) join product p using(product_id) join customer c on c.customer_id=o.customer_id left join plant pl on pl.plant_id=i.plant_id where {NC} and substr(o.order_date,1,4)='2025' and {where}")
G['H05']=round(100*isum("p.product_category_code='ELEC'")/isum("1"),1)
r=q(f"select p.product_name,sum(cast(i.order_quantity as real)) s from sales_order_item i join sales_order o using(sales_order_id) join product p using(product_id) where {NC} and substr(o.order_date,1,4)='2025' and p.unit_of_measure_code='EA' group by p.product_id order by s desc limit 2"); G['H06']=r[0][0]; G['_H06']=r
r=q("select pl.plant_name,sum(cast(shipped_quantity as real)) s from delivery d join plant pl using(plant_id) where substr(ship_date,1,4)='2025' and delivery_status_code<>'PLANNED' group by 1 order by s desc limit 2"); G['H07']=r[0][0]; G['_H07']=r
G['H08']=round(v("select avg(julianday(delivery_date)-julianday(ship_date)) from delivery d join plant pl using(plant_id) where pl.plant_name='Hamburg DC' and substr(ship_date,1,4)='2025' and delivery_status_code='DELIVERED'"),2)
r=q("select carrier_code,avg(julianday(delivery_date)-julianday(ship_date)) a from delivery where substr(ship_date,1,4)='2025' and delivery_status_code='DELIVERED' group by 1 order by a desc"); G['H09']=r[0][0]; G['_H09']=r
inv=lambda where,amt="cast(invoice_amount as real)": v(f"select sum(({amt})*{f('n.currency_code')}) from invoice n join sales_order o using(sales_order_id) join customer c on c.customer_id=o.customer_id where {where}")
G['H10']=round(100*inv("substr(invoice_date,1,4)='2025' and payment_status_code='OVERDUE'")/inv("substr(invoice_date,1,4)='2025'"),1)
r=q(f"select c.customer_name,sum((cast(invoice_amount as real)+cast(tax_amount as real))*{f('n.currency_code')}) s from invoice n join sales_order o using(sales_order_id) join customer c on c.customer_id=o.customer_id where c.customer_segment_code='PUB' and substr(invoice_date,1,4)='2025' and payment_status_code='OVERDUE' group by c.customer_id order by s desc limit 2"); G['H11']=r[0][0]; G['_H11']=r
G['H12']=round(100*v("select sum(opportunity_stage_code='WON')*1.0/count(*) from opportunity p join customer c using(customer_id) where c.customer_segment_code='ENT' and substr(opportunity_close_date,1,4)='2025' and opportunity_stage_code in ('WON','LOST')"),1)
r=q("select c.country_code,sum(opportunity_stage_code='WON')*1.0/count(*) w from opportunity p join customer c using(customer_id) where substr(opportunity_close_date,1,4)='2025' and opportunity_stage_code in ('WON','LOST') group by 1 order by w desc limit 2"); G['H13']=r[0][0]; G['_H13']=r
G['H14']=round(v(f"select sum(cast(expected_amount as real)*{f('p.currency_code')}) from opportunity p join customer c using(customer_id) where c.country_code='KR' and opportunity_stage_code in ('PROSPECT','PROPOSAL','NEGOTIATION')"),2)
r=q("select v.vendor_name,sum(cast(purchase_quantity as real)*cast(unit_cost_amount as real)) s from purchase_order p join vendor v using(vendor_id) where purchase_order_date between '2025-01-01' and '2025-06-30' group by v.vendor_id order by s desc limit 2"); G['H15']=r[0][0]; G['_H15']=r
G['H16']=round(100*v("select sum(case when v.payment_terms_code='NET60' then cast(purchase_quantity as real)*cast(unit_cost_amount as real) else 0 end)/sum(cast(purchase_quantity as real)*cast(unit_cost_amount as real)) from purchase_order p join vendor v using(vendor_id) where substr(purchase_order_date,1,4)='2024'"),1)
r=q(f"select v.vendor_name,sum(cast(i.net_amount as real)*{f('o.currency_code')}) s from sales_order_item i join sales_order o using(sales_order_id) join product p using(product_id) join vendor v on v.vendor_id=p.default_vendor_id where {NC} and substr(o.order_date,1,4)='2025' group by v.vendor_id order by s desc limit 2"); G['H17']=r[0][0]; G['_H17']=r
r=q("select pl.plant_name,sum(cast(on_hand_quantity as real)*cast(list_price_amount as real)) s from inventory iv join product p using(product_id) join plant pl using(plant_id) where snapshot_date='2026-02-14' group by 1 order by s desc limit 2"); G['H18']=r[0][0]; G['_H18']=r
G['H19']=round(v("select sum(cast(on_hand_quantity as real)*cast(list_price_amount as real)) from inventory iv join product p using(product_id) join plant pl using(plant_id) where snapshot_date='2026-02-14' and pl.plant_name='평택 공장' and p.product_category_code='ELEC'"),2)
r=q("""select p.product_name, cast(iv.on_hand_quantity as real)/(s.qty/12.0) cov from inventory iv join plant pl using(plant_id) join product p using(product_id)
 join (select d.product_id, sum(cast(shipped_quantity as real)) qty from delivery d join plant pl2 using(plant_id) where pl2.plant_name='인천 물류센터' and substr(ship_date,1,4)='2025' and delivery_status_code<>'PLANNED' group by 1) s on s.product_id=iv.product_id
 where pl.plant_name='인천 물류센터' and snapshot_date='2026-02-14' order by cov asc limit 2"""); G['H20']=r[0][0]; G['_H20']=r
wac="(select product_id, sum(cast(purchase_quantity as real)*cast(unit_cost_amount as real))/sum(cast(purchase_quantity as real)) c from purchase_order group by 1)"
r=q(f"select sum(cast(i.net_amount as real)*{f('o.currency_code')}), sum(cast(i.order_quantity as real)*w.c) from sales_order_item i join sales_order o using(sales_order_id) join product p using(product_id) join {wac} w on w.product_id=i.product_id where {NC} and substr(o.order_date,1,4)='2025' and p.product_category_code='CHEM'")[0]
nw=v(f"select count(*) from sales_order_item i join sales_order o using(sales_order_id) join product p using(product_id) where p.product_category_code='CHEM' and {NC} and substr(o.order_date,1,4)='2025' and i.product_id not in (select product_id from purchase_order)")
G['H21']=round(100*(r[0]-r[1])/r[0],1); G['_H21_items_without_po']=nw
G['H22']=round(100*v(f"select avg(cast(discount_rate as real)>=0.05) from sales_order_item i join sales_order o using(sales_order_id) join customer c on c.customer_id=o.customer_id where {NC} and substr(o.order_date,1,4)='2025' and c.customer_segment_code='SMB'"),1)
G['_H22_rates']=q("select min(cast(discount_rate as real)),max(cast(discount_rate as real)) from sales_order_item")
G['H23']=v(f"select count(*) from (select customer_id,min(order_date) m from sales_order o where {NC} group by 1) where substr(m,1,4)='2025'")
G['H24']=round(100*v(f"select avg(customer_id in (select customer_id from sales_order o where {NC} and substr(order_date,1,4)='2024')) from (select distinct customer_id from sales_order o where {NC} and substr(order_date,1,4)='2025')"),1)
r=q(f"select substr(order_date,1,7),count(*) n from sales_order o where {NC} and substr(order_date,1,4)='2025' group by 1 order by n desc limit 2"); G['H25']=r[0][0]; G['_H25']=r
G['H26']=round(v(f"select avg(cast(o.total_net_amount as real)*{f('o.currency_code')}) from sales_order o join customer c using(customer_id) where {NC} and substr(o.order_date,1,4)='2025' and c.customer_segment_code='PUB'"),2)
G['H27']=v(f"select count(distinct o.customer_id) from sales_order o join customer c using(customer_id) where {NC} and substr(o.order_date,1,4)='2025' and c.active_yn='N'")
G['H28']=v(f"select count(*) from (select c.customer_id, cast(c.credit_limit_amount as real) lim, sum((cast(invoice_amount as real)+cast(tax_amount as real))*{f('n.currency_code')}) s from invoice n join sales_order o using(sales_order_id) join customer c on c.customer_id=o.customer_id where payment_status_code in ('UNPAID','OVERDUE') group by c.customer_id) where s>0.1*lim")
G['H29']=round(100*isum("pl.plant_name in ('인천 물류센터','평택 공장','부산 물류센터')")/isum("1"),1)
a=v(f"select sum(cast(order_quantity as real)) from sales_order_item i join sales_order o using(sales_order_id) join plant pl using(plant_id) where {NC} and substr(o.order_date,1,4)='2025' and pl.plant_name='Texas Plant'")
b=v(f"select sum(cast(d.shipped_quantity as real)) from delivery d join sales_order_item i on i.sales_order_id=d.sales_order_id and i.order_line_number=d.order_line_number join sales_order o on o.sales_order_id=i.sales_order_id join plant pl on pl.plant_id=i.plant_id where {NC} and substr(o.order_date,1,4)='2025' and pl.plant_name='Texas Plant' and d.delivery_status_code='DELIVERED'")
G['H30']=round(100*b/a,1)
json.dump(G,open('/home/claude/exp/hard/gold/gold_sql.json','w'),ensure_ascii=False,indent=1,default=str)
for k,x in G.items(): print(k,x)
