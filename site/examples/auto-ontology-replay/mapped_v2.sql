WITH r AS (SELECT order_id, SUM(refunded_minor) AS refund_cents FROM refunds GROUP BY order_id)
SELECT c.region, SUM(o.gross_minor - COALESCE(r.refund_cents,0)) AS net_cents
FROM transactions o JOIN customers c ON o.buyer_id=c.id
LEFT JOIN r ON r.order_id=o.id WHERE o.state='paid'
GROUP BY c.region ORDER BY c.region;
