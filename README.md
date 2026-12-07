# OpenPolicy-KR
An early-stage Python example for transparent public policy cost-benefit analysis and discount-rate sensitivity analysis. Inspired by urban policy evaluation, including vacant housing interventions in South Korea.

## Usage
Requires Python 3; no external dependencies.

```sh
python policy.py example.csv --rates 0.03 0.045 0.06
```

The input CSV contains year (starting at zero), benefit and cost in consistent monetary units. Outputs are net present value (NPV) and benefit-cost ratio (BCR). The included data are synthetic, not actual research findings. This example does not account for uncertainty, distributional effects or non-monetized impacts.

## 한국어
정책의 비용과 편익을 할인하여 순현재가치 및 편익비용비율을 계산하고 할인율별 민감도를 비교하는 초기 예제입니다. 예제 데이터는 가상 수치입니다.

## License
MIT
