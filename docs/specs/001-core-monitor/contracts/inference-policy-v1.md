# Inference Policy v1

This document defines deterministic schema inference for DataPulse versioned
policy `inference-v1`.

Inference is profiling metadata. Declared contract conversion remains separate
and takes precedence for validation.

## Input

For each ordered source column:

* Complete bounded sequence of raw logical values.
* Source kind per value.
* Null mask after schema-level null classification.

No random, head-only or platform-dependent sampling is allowed.

## Output types

```text
string
integer
number
boolean
date
datetime
unknown
```

## Empty/null columns

If no non-null values remain, infer `unknown`.

## CSV text inference

Every non-null value must satisfy one candidate grammar. Candidate precedence:

1. `boolean`
2. `integer`
3. `number`
4. `date`
5. `datetime`
6. `string`

### Boolean candidate

Every value is case-insensitive `true` or `false`.

### Integer candidate

Every value:

* Matches optional sign plus canonical decimal integer.
* Uses `0` for zero.
* Has no leading zeroes for non-zero magnitude.
* Fits signed 64-bit.

This conservative leading-zero rule ensures undeclared identifiers such as
`01` profile as string.

### Number candidate

Every value:

* Contains a decimal point.
* Matches optional sign, digits, dot and one or more fractional digits.
* Converts to finite binary64.
* Does not underflow a non-zero textual value to zero.

Integer-looking columns are handled by the earlier integer candidate.

### Date candidate

Every value matches strict ISO `YYYY-MM-DD` and is a valid calendar date.

### Datetime candidate

Every value is a strict ISO-8601 datetime. Mixed timezone-aware and naive
values infer `string`.

### String fallback

If no candidate accepts the complete non-null column, infer `string`.

## XLSX inference

Native cell kinds map:

| Native non-null kind | Candidate |
| --- | --- |
| string | `string` |
| boolean | `boolean` |
| finite integral number in signed-64 range | `integer` |
| other finite number | `number` |
| date | `date` |
| datetime | `datetime` |
| formula cached value | Candidate of the cached native value |
| error/unsupported | `string` |

Column reduction:

* One candidate kind infers that kind.
* `integer` plus `number` promotes to `number`.
* Any other mixed candidate set infers `string`.
* Date plus datetime does not promote.
* Native string values are not parsed as numbers/dates in a mixed XLSX column.

## Declared type interaction

Declared type never changes inferred type. Reports store both:

```json
{
  "declared_type": "string",
  "inferred_type": "string"
}
```

A CSV text identifier `01` declared string remains raw string and infers string.

## Counts and examples

* `null_count` counts classified nulls.
* `unique_value_count` counts distinct non-null logical values.
* Exact count is required within MVP resource limits.
* Examples are the first distinct non-null raw values in source-row order.
* Example count is bounded by `sample_limit`.
* `sample_limit: 0` produces no examples.

## Policy metadata

Every profile records:

```text
inference_policy_version: inference-v1
```

A behavior change requires a new policy version and compatibility review.
