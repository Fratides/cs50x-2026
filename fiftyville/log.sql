-- Keep a log of any SQL queries you execute as you solve the mystery.

SELECT year, description FROM crime_scene_reports
WHERE month = 7 AND day = 28
AND street = 'Humphrey Street';

SELECT name, Transcript
FROM interviews
WHERE year = 2025 AND month = 7
AND day = 28
AND transcript LIKE '%bakery%';

SELECT hour, minute, license_plate
FROM bakery_security_logs
WHERE year = 2025 AND month = 7
AND day = 28
AND hour = 10 AND minute BETWEEN 15
AND 25 AND activity = 'exit';

SELECT people.name, people.phone_number, people.passport_number, people.license_plate
FROM people
JOIN bank_accounts ON people.id = bank_accounts.person_id
JOIN atm_transactions ON bank_accounts.account_number = atm_transactions.account_number
WHERE atm_transactions.year = 2025 AND atm_transactions.month = 7 AND atm_transactions.day = 28
AND atm_transactions.atm_location = 'Leggett Street'
AND atm_transactions.transaction_type = 'withdraw';


SELECT caller, receiver, duration FROM phone_calls
WHERE year = 2025 AND month = 7
AND day = 28 AND duration < 60;


SELECT flights.id, flights.hour, flights.minute, airports.city
FROM flights
JOIN airports ON flights.destination_airport_id = airports.id
WHERE flights.origin_airport_id = (SELECT id FROM airports WHERE city = 'Fiftyville')
AND flights.year = 2025 AND flights.month = 7 AND flights.day = 29
ORDER BY flights.hour ASC, flights.minute ASC
LIMIT 1;

SELECT people.name, people.phone_number, phone_calls.receiver
FROM people
JOIN phone_calls ON people.phone_number = phone_calls.caller
JOIN passengers ON people.passport_number = passengers.passport_number
WHERE phone_calls.year = 2025 AND phone_calls.month = 7 AND phone_calls.day = 28
  AND phone_calls.duration < 60
  AND passengers.flight_id = 36;



SELECT name FROM people WHERE phone_number = '(375) 555-8161';


