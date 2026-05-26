# Information Theory Plan

## Scope

This book covers information theory at S3 level: entropy, lossless and lossy source coding, channel models, mutual information, channel capacity, typicality, error-correcting codes, network rate regions, and statistical-learning links.

## Dependency Notes

The filesystem order is preserved. Chapter 4 now contains the mutual-information bridge needed for capacity before Chapter 5 deepens mutual information identities and inequalities.

## Chapter DAG

```mermaid
flowchart LR
    C1[01-entropy] --> C2[02-source-coding]
    C1 --> C3[03-channel-models]
    C3 --> C4[04-channel-capacity]
    C1 --> C5[05-mutual-information]
    C3 --> C5
    C5 --> C4
    C5 --> C6[06-typicality]
    C6 --> C7[07-error-correcting-codes]
    C5 --> C8[08-rate-distortion]
    C5 --> C9[09-information-geometry]
    C5 --> C10[10-network-information]
    C9 --> C11[11-statistical-learning-links]
    C4 --> C12[12-information-theory-synthesis]
    C8 --> C12
    C10 --> C12
```
