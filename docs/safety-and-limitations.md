# Safety and limitations

[← Back to README](../README.md)

```mermaid
flowchart TB
    Q([Question]) --> R[Retrieve passages]
    R --> M[Model with instruction:<br/>say you do not know<br/>if unsure]
    M --> A([Answer])
    A --> H[Check with a<br/>health professional]
```

## Limitations

- Answers can be wrong, even with retrieved text.
- There is no emergency detection, and no source citations are shown.
- Reference books can be out of date.
- There is no login or rate limit, so do not expose it publicly without both.
- Questions and answers are printed to the server log. Do not enter personal health details.
- Answer quality has not been evaluated.
