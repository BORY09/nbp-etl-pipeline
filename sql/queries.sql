-- Obliczanie zmienności kursu dzień do dnia oraz średniej 7-dniowej bezpośrednio w SQL
SELECT 
    date,
    rate,
    -- Kurs z dnia poprzedniego
    LAG(rate) OVER (ORDER BY date) as previous_rate,
    -- Procentowa zmiana
    ((rate - LAG(rate) OVER (ORDER BY date)) / LAG(rate) OVER (ORDER BY date)) * 100 as pct_change,
    -- Średnia krocząca obliczona silnikiem bazy danych
    AVG(rate) OVER (ORDER BY date ROWS BETWEEN 6 PRECEDING AND CURRENT ROW) as sql_rolling_avg
FROM currency_rates
ORDER BY date DESC;