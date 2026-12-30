# Failed Login Detector

A small Python script that reads a log file, counts failed logins per IP address and flags any IP with 5 or more failures as a possible brute-force attack.

## How to run

```
python3 detector.py
```

## Example output

```
Failed login report
ALERT: 192.168.1.20 had 5 failed logins (possible brute force)
10.0.0.8: 1 failed login(s)
```

## Notes

- auth.log is sample data with made-up IP addresses.
- Built on an iPhone using a-Shell as part of my cybersecurity learning journey.
- Next steps: save results to a report file and set the threshold from the command line.