# Computer Vision Plan

## Scope

This book covers computer vision at S3 level.

## Aquinas Article Policy

Teaching chapters use a question, objections, contrary principle, main answer, and replies. Notation tables and appendices may record accepted exceptions.

## Chapter DAG

```mermaid
flowchart LR
    C1[01-image-formation] --> C2[02-filtering]
    C2[02-filtering] --> C3[03-edges-and-corners]
    C3[03-edges-and-corners] --> C4[04-feature-descriptors]
    C4[04-feature-descriptors] --> C5[05-geometry-and-calibration]
    C5[05-geometry-and-calibration] --> C6[06-stereo]
    C6[06-stereo] --> C7[07-motion]
    C7[07-motion] --> C8[08-segmentation]
    C8[08-segmentation] --> C9[09-object-recognition]
    C9[09-object-recognition] --> C10[10-deep-vision]
    C10[10-deep-vision] --> C11[11-detection]
    C11[11-detection] --> C12[12-tracking]
    C12[12-tracking] --> C13[13-reconstruction]
    C13[13-reconstruction] --> C14[14-computer-vision-synthesis]
```
