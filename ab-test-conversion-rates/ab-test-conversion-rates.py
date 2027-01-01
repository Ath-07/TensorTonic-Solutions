import math
from statistics import NormalDist

def ab_test_conversion(control_conversions: int, control_n: int, treatment_conversions: int, treatment_n: int, alpha: float = 0.05) -> dict:
    """
    Returns lift, z, p_value, ci_low, ci_high and significant for a two-proportion z-test.
    """
    control_rate = control_conversions / control_n
    treatment_rate = treatment_conversions / treatment_n

    lift = treatment_rate - control_rate

    pooled_rate = (control_conversions + treatment_conversions) / (control_n + treatment_n)
    pooled_stderr = (pooled_rate * (1 - pooled_rate) * (1 / control_n + 1 / treatment_n))**(1/2)

    if pooled_stderr == 0:
        z = 0.0
        p_value = 1.0
    else:
        z = lift / pooled_stderr
        p_value = 2 * NormalDist().cdf(-abs(z))

    unpooled_stderr = (control_rate * ((1 - control_rate) / control_n) + treatment_rate * (1 - treatment_rate) / treatment_n)**(1/2)

    z_critical = NormalDist().inv_cdf(1 - alpha / 2)

    margin = z_critical * unpooled_stderr
    ci_low = lift - margin
    ci_high = lift + margin

    significant = p_value < alpha

    return {
        "lift": float(lift),
        "z": float(z),
        "p_value": float(p_value),
        "ci_low": float(ci_low),
        "ci_high": float(ci_high),
        "significant": bool(significant)
    }
    pass
