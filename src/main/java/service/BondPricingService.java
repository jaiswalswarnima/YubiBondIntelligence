package service;

import model.CashFlow;

import java.math.BigDecimal;
import java.math.MathContext;
import java.math.RoundingMode;
import java.util.List;

public class BondPricingService {

    private static final MathContext MC =
            new MathContext(20, RoundingMode.HALF_UP);

    public BigDecimal calculateBondPrice(
            List<CashFlow> cashFlows,
            BigDecimal annualYield,
            int paymentsPerYear) {

        if (cashFlows == null || cashFlows.isEmpty()) {
            throw new IllegalArgumentException("Cash flows are required");
        }

        if (annualYield == null ||
                annualYield.compareTo(BigDecimal.ZERO) < 0) {
            throw new IllegalArgumentException("Yield cannot be negative");
        }

        if (paymentsPerYear <= 0) {
            throw new IllegalArgumentException("Invalid payment frequency");
        }

        BigDecimal periodicYield = annualYield.divide(
                BigDecimal.valueOf(paymentsPerYear), MC);

        BigDecimal discountFactor = BigDecimal.ONE;
        BigDecimal bondPrice = BigDecimal.ZERO;

        for (CashFlow flow : cashFlows) {

            discountFactor = discountFactor.multiply(
                    BigDecimal.ONE.add(periodicYield), MC);

            BigDecimal cashFlowAmount = flow.getTotalAmount();

            BigDecimal presentValue = cashFlowAmount.divide(
                    discountFactor, MC);

            bondPrice = bondPrice.add(presentValue, MC);
        }

        return bondPrice.setScale(2, RoundingMode.HALF_UP);
    }
}