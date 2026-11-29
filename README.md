# SHA-1 digest claim audit

An offline static audit of documented sha-1-digest claims against Python source calls. It reads root README and docs Markdown prose and inspects Python syntax without executing it.

```
sha1-validation-claim-audit audit [repo] [--json] [--verbose] [--fail-on high|medium] [--ignore PREFIX]
python3 -m sha1_validation_claim_audit audit [repo]
```

The default threshold is high; repeat the ignore option for multiple path prefixes. Exit status is 0 for pass, 2 for findings at the threshold, and 1 for usage or input errors. Test-only evidence produces a medium finding.

```
documented-sha1-validation-claim-false
documented-no-sha1-validation-claim-false
```

## Matched phrases

```
validate sha1
validates sha1
validating sha1
sha1 validation
sha1 validations
sha1 validator
sha1 validation check
sha1 check
check sha1
verify sha1
sha1 verification
sha1 is valid
sha1 is invalid
valid sha1
invalid sha1
sha1 validity
sha1 format validation
validate sha1 format
sha1 length validation
sha1 character validation
is valid sha1
is sha1 valid
sha1 validation library
sha1 validation function
sha1 validation tool
checks sha1
checking sha1
verifies sha1
verifying sha1
validate sha1 hash
validates sha1 hash
validating sha1 hash
sha1 hash validation
sha1 hash validations
sha1 hash validator
sha1 hash validation check
sha1 hash check
check sha1 hash
verify sha1 hash
sha1 hash verification
sha1 hash is valid
sha1 hash is invalid
valid sha1 hash
invalid sha1 hash
sha1 hash validity
sha1 hash format validation
validate sha1 hash format
is valid sha1 hash
is sha1 hash valid
sha1 hash validation library
no sha1 validation
does not validate sha1
no sha1 validator
no sha1 validation check
does not support sha1 validation
without sha1 validation
sha1 validation not supported
sha1 validation not available
cannot validate sha1
cannot check sha1
does not check sha1
no sha1 check
does not verify sha1
no sha1 verification
sha1 validation not implemented
does not validate sha1 format
no sha1 hash validation
does not validate sha1 hash
no sha1 hash validator
sha1 hash validation not supported
cannot validate sha1 hash
does not verify sha1 hash
no sha1 hash verification
sha1 hash validation not implemented
```

```
sha1
sha1 hash
secure hash algorithm 1
digest
hex
checksum
hash
string
```

## Phrase hazards

```
validate sha1
```

The bare phrase above can describe a manual runbook step.

```
sha1 validation
```

The bare phrase above can describe a roadmap feature.

```
sha1 validator
```

The bare phrase above can describe a hosted web page.

```
sha1 check
```

The bare phrase above can describe a field-presence lint rule.

```
check sha1
```

The bare phrase above can describe a manual runbook step.

```
verify sha1
```

The bare phrase above can describe a visual account confirmation.

```
sha1 validation check
```

The bare phrase above can describe a field-presence check.

```
valid sha1
```

The bare phrase above can appear as example output.

```
sha1 is valid
```

The bare phrase above can appear as example error text.

```
sha1 is invalid
```

The bare phrase above can name a configuration flag or column.

```
sha1 validity
```

The bare phrase above can describe a format without code.

```
sha1 format validation
```

The bare phrase above can describe a shape-only check.

```
validate sha1 format
```

The bare phrase above can name a specification section.

```
validate sha1 hash
```

The bare phrase above can describe a manual runbook step.

```
sha1 hash validation
```

The bare phrase above can describe a manual runbook step.

```
check sha1 hash
```

The bare phrase above can describe a manual runbook step.

```
verify sha1 hash
```

The bare phrase above can name a specification section.

```
sha1 hash check
```

The bare phrase above can name a reference-data checklist item.

```
sha1 hash validation check
```

The bare phrase above can describe a result from an external platform.

```
sha1 hash validator
```

The bare phrase above alone names a string without judging it.

```
sha1
```

The bare phrase above alone does not claim a judgement.

```
sha1 hash
```

The bare phrase above alone does not claim a judgement.

```
secure hash algorithm 1
```

The bare phrase above alone does not claim a judgement.

```
digest
```

The bare phrase above alone does not claim a judgement.

```
hex
```

The bare phrase above alone does not claim a judgement.

```
checksum
```

The bare phrase above alone does not claim a judgement.

```
hash
```

The bare phrase above alone does not claim a judgement.

```
string
```

The bare phrase above alone does not claim a judgement.

## Limitations

A conversion call returns an empty string and never judges a string.

A network fetch asks a service for a record and never judges a string.

A direct parse is a shape check, not a library judgement.

A Handle call judges a wider namespace and is not recognised.

A DOI call judges a digital object identifier string and is not recognised.

An arXiv call judges a preprint identifier string and is not recognised.

A PMID call judges a bare integer string and is not recognised.

A VIAF call judges a virtual authority file identifier string and is not recognised.

An ISBN call judges a book number string and is not recognised.

An ISSN call judges a serial number string and is not recognised.

An ARK call judges an archival resource key string and is not recognised.

The validators package provides a second route through a bool-or-error predicate.

The stdnum package does not provide the relevant route.

Strings, comments, imports and bare references do not establish a call.

Syntax errors prevent source evidence.

Calls split across modules do not combine into evidence.

A subprocess invocation does not count.

Roadmap, changelog and TODO prose can produce claims without implemented code.

The library does not establish registration of any string.

There is no check digit, so any string matching the loose shape passes the shape check.

The shape is fixed: forty hex characters, case-insensitive.

An all-zero string is accepted: forty zeroes pass the shape check.

A lowercase string is accepted: da39a3ee5e6b4b0d3255bfef95601890afd80709 is accepted.

An uppercase string is accepted: DA39A3EE5E6B4B0D3255BFEF95601890AFD80709 is accepted.

A mixed-case string is accepted.

A 39-character string fails the shape check.

A 41-character string fails the shape check.

A non-hex character fails the shape check: a leading g is rejected.

A leading space fails the shape check.

A trailing space fails the shape check.

A trailing newline passes the shape check for one route and fails it for the other.

A trailing tab fails the shape check.

A trailing carriage return fails the shape check.

A fullwidth digit fails the shape check.

A trailing double newline fails the shape check.

A space inside the digest fails the shape check.

An empty string fails the shape check.

A conversion call never judges: to_url returns an empty string for a digest string.

A normalizing call never judges: normalize_pid returns its input unchanged for any input.

A normalizing call through normalize_pid returns garbage unchanged for garbage input.

A detection call on a digest string returns the digest scheme.

A detection call on a DOI returns doi and handle.

A detection call on garbage returns nothing.

An integer input raises an error instead of judging.

A None input raises an error instead of judging.

A bytes input raises an error instead of judging.

A URL call rejects a digest string and is not recognised.

A Handle call returns no match for a digest string and is not recognised.

An IRI call rejects every digest string and is not recognised.

The idutils predicate returns a match object or None, not a boolean.

The validators predicate returns True or an error object, never False.

The judgement is never whether a record exists.

A digest string is not a URL, so a URL call never judges it.

An ADS code fails the shape check: 2021ApJ...912...45S is rejected.

A bare DOI fails the shape check: 10.1000/xyz is rejected.

An ASCL identifier fails the shape check: ascl:2101.001 is rejected.

A direct regular-expression match is a regex match, not a validation call.

Computing a digest never judges a string: a hash call computes, it does not judge.

A file-hashing call computes a digest for file bytes and never judges a string.

The two routes disagree on a trailing newline.

A neighbouring hash call judges a different length and is not recognised.

A git object lookup fetches an object and never judges a string.

The bare sha1 package on the public index computes file digests and never judges a string.

The two predicates also differ on non-string input: idutils raises TypeError while validators returns an error object. Neither folds fullwidth digits. No normalize_sha1 helper exists. The idutils regular expression uses a character class and match, while validators uses case-insensitive fullmatch.

## Differentiation

computing a digest from bytes (the hash-computation family); hashing a file's bytes to produce a digest (the file-hashing family); looking a digest string up in a git object store (the git-object-lookup family); reading a digest string out of text or a document (the extraction family); checking whether a string is a well-formed md5 digest string (the md5 family); checking whether a string is a well-formed sha256 digest string (the sha256 family); checking whether a string is a well-formed sha512 digest string (the sha512 family); checking whether a string is a well-formed digital object identifier string (the doi family); checking whether a string is a well-formed handle-system string (the handle family); checking whether a string is a well-formed archival resource key (the ark family); checking whether a string is a well-formed preprint identifier string (the arxiv family); checking whether a string is a well-formed bare decimal integer string (the pmid family); checking whether a string is a well-formed PubMed Central ID string (the pmcid family); checking whether a string is a well-formed researcher identifier string (the orcid family); checking whether a serial number passes the ISSN check digit (the issn family); checking whether a book number passes the ISBN-10 / ISBN-13 check digit (the isbn family); checking whether a URL is well-formed (the url family); checking whether a string is a well-formed ror string (the ror family); checking whether a string is a well-formed virtual authority file identifier string (the viaf family); checking whether a string is a well-formed wikidata identifier string (the wikidata family); checking whether a string is a well-formed integrated authority file identifier string (the gnd family); checking whether a string is a well-formed software-heritage string (the swh family); checking whether a string is a well-formed openalex identifier string (the openalex family); checking whether a string is a well-formed name identifier string (the isni family); checking whether a library identifier string is well-formed (the isil family); checking whether a string is a well-formed text-content string (the istc family); checking whether a string is a well-formed science-resource string (the cstr family); checking whether a string is a well-formed research-resource string (the rrid family); checking whether a string is a well-formed uniform resource name string (the urn family); checking whether a string is a well-formed package url string (the package-url family); checking whether a string is a well-formed ads bibliographic code string (the ads family); checking whether a string is a well-formed life science identifier string (the lsid family); checking whether a string is a well-formed persistent uniform resource locator string (the purl family); checking whether a barcode number string is well-formed (the ean family); checking whether a barcode number string is well-formed (the gtin family); checking whether a card number is well-formed (the credit-card family); checking whether an email address is well-formed (the email family); checking whether a phone number is well-formed (the phone family); checking whether a universally unique identifier string is well-formed (the uuid family); checking whether a string is a well-formed six-letter classification string (the cfi family); checking whether a creditor-reference string is well-formed (the creditor-reference family); reading a classification string out of a document (the classification-code-extraction family); looking a string up by its classification code (the classification-code-lookup family); assigning a new classification code to a string (the classification-code-assignment family); checking whether a string is a well-formed hal identifier string (the hal family). The checking whether input is checked at all (the generic validation family), checking whether a bank account number passes the IBAN check digit (the IBAN-validation family), checking whether a version string is a well-formed semantic version (the semver-validation family), checking whether a hardware address string is well-formed (the MAC-address-validation family), checking whether a business identifier code string is well-formed (the BIC-validation family), checking whether a cron-expression string is well-formed (the cron-expression-validation family), turning a cron-expression string into a human-readable sentence (the cron-expression-description family), checking whether anything runs on a schedule (the scheduled-execution family), checking whether a date string is well-formed (the date-validation family), checking whether a call times out (the timeout family), checking whether a payment is processed (the payment-processing family), reading a card number out of a document (the credit-card-extraction family), checking whether a user is authenticated (the auth family), hashing a password (the password-hashing family), generating a password (the password-generation family), encrypting a PDF (the PDF-encryption family), sending an email (the email-sending family), sending a text message (the SMS-sending family), reading data out of a document (the document-extraction family), scanning a barcode (the barcode-scanning family), checking whether a password is strong (the password-strength family), checking whether a document matches a JSON Schema (the JSON-Schema-validation family), checking whether a domain name is well-formed (the domain-validation family), checking whether an IP address is well-formed (the IP-validation family), parsing JSON (the JSON-parsing family), matching a regular expression (the regex family), parsing a URL (the URL-parsing family), fetching a URL (the URL-fetching family), resolving a domain name (the DNS family), generating a barcode (the barcode-generation family), reading an account number out of a document (the account-extraction family), reading a vehicle identification number out of a document (the VIN-extraction family), decoding a vehicle identification number (the VIN-decoding family), looking up a vehicle identification number's history (the VIN-history-lookup family), checking whether a hex color string is well-formed (the hex-color-validation family), checking whether a chemical registry number string is well-formed (the CASRN-validation family), checking whether a stock-exchange identifier string is well-formed (the SEDOL-validation family), checking whether a securities identifier string is well-formed (the ISIN-validation family), looking up a securities identifier's record (the ISIN-record-query family), reading a securities identifier out of a document (the ISIN-extraction family), checking whether a security identifier string is well-formed (the CUSIP-validation family — a CUSIP is a 9-character security identifier with a mod-10 check digit, and judging one says nothing about a SHA-1 digest), checking whether a device identifier string is well-formed (the IMEI-validation family), checking whether a mobile equipment identifier string is well-formed (the MEID-validation family), checking whether a legacy mobile equipment identifier string is well-formed (the ESN-validation family), checking whether a music number string is well-formed (the ISMN-validation family), checking whether an audiovisual number string is well-formed (the ISAN-validation family), checking whether a release identifier string is well-formed (the GRid-validation family), checking whether a serial number string is well-formed (the generic-serial-number family), checking whether a financial instrument identifier string is well-formed (the FIGI-validation family), looking up a financial instrument identifier's record (the FIGI-record-query family), reading a financial instrument identifier out of a document (the FIGI-extraction family), checking whether a recording code string is well-formed (the ISRC-validation family), checking whether an Ethereum address string is well-formed (the Ethereum-address-validation family), checking whether a Binance Smart Chain address string is well-formed (the Binance-Smart-Chain-address-validation family), checking whether a Tron address string is well-formed (the Tron-address-validation family), checking whether a Litecoin address string is well-formed (the Litecoin-address-validation family), checking whether a Dogecoin address string is well-formed (the Dogecoin-address-validation family), checking whether a bitcoin address string is well-formed (the bitcoin-address-validation family), checking whether a transaction hash string is well-formed (the transaction-hash-validation family), checking whether a private key string is well-formed (the private-key-validation family), looking up a balance or transactions on a block explorer (the block-explorer family), generating an address (the address-generation family), reading an address out of a document (the address-extraction family), confirming receipt of a payment (the payment-receipt family), reading a spreadsheet (the spreadsheet-reading family), generating a spreadsheet (the spreadsheet-generation family), reading a Word document (the Word-reading family), generating a Word document (the Word-generation family), reading a presentation (the presentation-reading family), generating a presentation (the presentation-generation family), extracting text from a PDF (the PDF-extraction family), generating a PDF (the PDF-generation family), merging PDFs (the PDF-merging family), splitting a PDF (the PDF-splitting family), rotating a PDF (the PDF-rotation family), filling a PDF form (the PDF-form-filling family), watermarking a PDF (the PDF-watermarking family), redacting a PDF (the PDF-redaction family), compressing a PDF (the PDF-compression family), annotating a PDF (the PDF-annotation family), checking whether a container number string is well-formed (the container-number-validation family), checking whether a ship number string is well-formed (the IMO-validation family), checking whether a subscriber identity string is well-formed (the IMSI-validation family), checking whether a tax identifier string is well-formed (the VATIN-validation family), checking whether a structured creditor reference string is well-formed (the creditor-reference-validation family), checking whether a classification string is well-formed (the classification-validation family), checking whether a six-character classification string is well-formed (the CFI-validation family).
