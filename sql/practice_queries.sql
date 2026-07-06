-- ============================================
-- IT Support Ticket System - SQL Practice
-- ============================================

-- 1. すべてのチケットを取得
SELECT *
FROM tickets
ORDER BY id DESC;


-- 2. 未完了チケットを取得
SELECT *
FROM tickets
WHERE status != 'closed'
ORDER BY created_at ASC;


-- 3. 完了済みチケットを取得
SELECT *
FROM tickets
WHERE status = 'closed'
ORDER BY closed_at DESC;


-- 4. 優先度が高いチケットを取得
SELECT *
FROM tickets
WHERE priority = 'high'
ORDER BY created_at ASC;


-- 5. カテゴリ別のチケット件数を集計
SELECT
    category,
    COUNT(*) AS ticket_count
FROM tickets
GROUP BY category
ORDER BY ticket_count DESC;


-- 6. ステータス別のチケット件数を集計
SELECT
    status,
    COUNT(*) AS ticket_count
FROM tickets
GROUP BY status
ORDER BY ticket_count DESC;


-- 7. 優先度別のチケット件数を集計
SELECT
    priority,
    COUNT(*) AS ticket_count
FROM tickets
GROUP BY priority
ORDER BY ticket_count DESC;


-- 8. 担当者別のチケット件数を集計
SELECT
    assigned_to,
    COUNT(*) AS ticket_count
FROM tickets
GROUP BY assigned_to
ORDER BY ticket_count DESC;


-- 9. 完了済みチケットの平均対応時間を算出
SELECT
    AVG(closed_at - created_at) AS average_resolution_time
FROM tickets
WHERE status = 'closed'
  AND closed_at IS NOT NULL;


-- 10. 完了済みチケットごとの対応時間を確認
SELECT
    id,
    title,
    category,
    priority,
    created_at,
    closed_at,
    closed_at - created_at AS resolution_time
FROM tickets
WHERE status = 'closed'
  AND closed_at IS NOT NULL
ORDER BY resolution_time DESC;


-- 11. カテゴリ別の平均対応時間を算出
SELECT
    category,
    AVG(closed_at - created_at) AS average_resolution_time
FROM tickets
WHERE status = 'closed'
  AND closed_at IS NOT NULL
GROUP BY category
ORDER BY average_resolution_time DESC;


-- 12. 長時間オープン状態の未完了チケットを取得
SELECT
    id,
    title,
    status,
    priority,
    category,
    assigned_to,
    created_at
FROM tickets
WHERE status != 'closed'
ORDER BY created_at ASC;


-- 13. 特定担当者の未完了チケットを取得
SELECT
    id,
    title,
    status,
    priority,
    category,
    created_at
FROM tickets
WHERE assigned_to = 'Helpdesk'
  AND status != 'closed'
ORDER BY created_at ASC;


-- 14. 最近作成されたチケット5件を取得
SELECT
    id,
    title,
    category,
    priority,
    status,
    created_at
FROM tickets
ORDER BY created_at DESC
LIMIT 5;


-- 15. Networkカテゴリかつ優先度highのチケットを取得
SELECT
    id,
    title,
    status,
    assigned_to,
    created_at
FROM tickets
WHERE category = 'Network'
  AND priority = 'high'
ORDER BY created_at ASC;