


stats_query = """
    SELECT
    SUM(CASE WHEN queue = 0 THEN 1 ELSE 0 END) AS new,
    SUM(CASE WHEN queue = 1 THEN 1 ELSE 0 END) AS learn,
    SUM(CASE WHEN queue = 2 THEN 1 ELSE 0 END) AS review,
    SUM(CASE WHEN queue IN (-2, -3) THEN 1 ELSE 0 END) AS buried,
    SUM(CASE WHEN queue = -1 THEN 1 ELSE 0 END) AS suspended,
    SUM(CASE WHEN type IN (2, 3) AND ivl < 21 AND NOT queue IN (-1, -2, -3) THEN 1 ELSE 0 END) AS young,
    SUM(CASE WHEN type IN (2, 3) AND ivl >= 21 AND NOT queue IN (-1, -2, -3) THEN 1 ELSE 0 END) AS mature,
    --להיום
    SUM(CASE WHEN queue IN (2, 3) AND due = {days_from_crt} THEN 1
             WHEN queue IN (1, 4) AND ((due - {next_anki_day_start}) / 86400) = 0 THEN 1
             ELSE 0
        END) AS due,
    --באיחור
    SUM(CASE
        WHEN ((queue IN (2, 3) AND due <= {days_from_crt})
             OR (queue IN (1, 4) AND due <= {current_epoch_1200}))
        AND NOT ((queue IN (2, 3) AND due = {days_from_crt})
                 OR (queue IN (1, 4) AND ((due - {next_anki_day_start}) / 86400) = 0))
        THEN 1
        ELSE 0
    END) AS overdue,
--נוספו היום    
    SUM(CASE WHEN id > {start_of_anki_epoche_day}000  THEN 1 ELSE 0 END) AS added
FROM cards;
"""

decks_stats_query ="""
SELECT
    c.did AS deck_id,
    -- overdue
    SUM(CASE
        WHEN (((c.queue in (2,3) and c.due <= {days_from_crt}) or (c.queue in (1,4) and c.due <= {current_epoch_1200})) and not ((c.queue in (2,3) and
                                  (case when c.odue != 0 then c.odue else c.due end) = {days_from_crt}) or (c.queue in (1,4) and
                                  (((case when c.odue != 0 then c.odue else c.due end) - {next_anki_day_start}) / 86400) = 0)))
        THEN 1
        ELSE 0
    END) AS overdue_count,

    -- total cards
    SUM(CASE
        WHEN (c.did IS NOT NULL) OR (c.odid != 0 AND c.odid IS NOT NULL)
        THEN 1
        ELSE 0
    END) AS total_cards_count,

    -- tomorrow
        SUM(((c.queue in (2,3) and  
                 (case when c.odue != 0 then c.odue else c.due end) = {days_from_crt_1}) or (c.queue in (1,4) and
                     (((case when c.odue != 0 then c.odue else c.due end) - {next_anki_day_start_86400}) / 86400) = 0)))
                      AS tomorrow_count,
    --today
    SUM(((c.queue in (2,3) and  
                 (case when c.odue != 0 then c.odue else c.due end) = {days_from_crt}) or (c.queue in (1,4) and
                     (((case when c.odue != 0 then c.odue else c.due end) - {next_anki_day_start}) / 86400) = 0)))
 as today,
    -- suspended
    SUM(CASE
        WHEN (c.did IS NOT NULL AND c.queue = -1)
        THEN 1
        ELSE 0
    END) AS suspended_count,

    -- answered
    SUM(CASE
        WHEN(c.id in (select cid from revlog where id >= {start_of_anki_epoche_day}000 and ease >= 0))
        THEN 1
        ELSE 0
    END) AS answered_count,

    -- new
    SUM(CASE
        WHEN (c.type = 0 and not c.queue in (-1, -2,-3) AND (c.did IS NOT NULL OR (c.odid != 0 AND c.odid IS NOT NULL)))
        THEN 1
        ELSE 0
    END) AS new_count

FROM cards c
GROUP BY c.did;"""
