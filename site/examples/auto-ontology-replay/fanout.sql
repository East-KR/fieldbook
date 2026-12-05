SELECT c.region, SUM(o.amount_cents-COALESCE(r.amount_cents,0)) AS net_cents
FROM orders o JOIN customers c ON o.customer_id=c.id
LEFT JOIN refunds r ON r.order_id=o.id WHERE o.status='paid'
GROUP BY c.region ORDER BY c.region;
