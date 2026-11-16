# Python Academy privacy

Lessons, submitted Python code, drafts, quiz results and progress are stored locally on the computer. This update adds no analytics or crash-reporting service. External exercise links open third-party websites governed by their own policies.

Activation sends the entered name, a derived installation identifier, request identifier and activation code to the configured licence server over HTTPS. The server also processes the connection IP for rate limiting and stores licence/request records in SQLite. The configured Telegram administrator receives the name, abbreviated installation identifier and one-time code. The application does not send lesson code or learning progress with these requests.

The operator must publish its contact details and a retention/deletion policy before release, secure the database and backups, and limit access to Telegram and signing keys. Deleting local progress does not delete server activation records. Contact the operating academy for deletion of those records.
