
package service;

import java.math.BigDecimal;
import java.math.MathContext;
import java.math.RoundingMode;
import java.time.LocalDate;
import java.util.List;
import model.CashFlow;

public class BondPricingService {

    private static final MathContext MC =
            new MathContext(20, RoundingMode.HALF_UP);

    public BigDecimal calculateBondPrice(
            List<CashFlow> cashFlows,
            BigDecimal annualYield,
            int paymentsPerYear) {

        if (cashFlows == null || cashFlows.isEmpty()) {
            throw new IllegalArgumentException(
                    "Cash flows cannot be empty");
        }

        if (annualYield == null) {
            throw new IllegalArgumentException(
                    "Annual yield cannot be null");
        }

        if (paymentsPerYear <= 0) {
            throw new IllegalArgumentException(
                    "Invalid payment frequency");
        }

        BigDecimal periodicYield = annualYield.divide(
                BigDecimal.valueOf(paymentsPerYear), MC);

        if (periodicYield.compareTo(BigDecimal.ONE.negate()) <= 0) {
            throw new IllegalArgumentException(
                    "Periodic yield must be greater than -100%");
        }

        BigDecimal discountFactor = BigDecimal.ONE;
        BigDecimal bondPrice = BigDecimal.ZERO;

        LocalDate previousDate = null;

        for (CashFlow flow : cashFlows) {

            if (flow == null) {
                throw new IllegalArgumentException(
                        "Cash flow cannot be null");
            }

            if (previousDate != null &&
                    !flow.paymentDate().isAfter(previousDate)) {
                throw new IllegalArgumentException(
                        "Cash flows must be in chronological order");
            }

            discountFactor = discountFactor.multiply(
                    BigDecimal.ONE.add(periodicYield), MC);

        
                    BigDecimal presentValue = flow.getTotalAmount()
                    .divide(discountFactor, MC);

            bondPrice = bondPrice.add(presentValue, MC);

            previousDate = flow.paymentDate();
        }

        return bondPrice.setScale(2, RoundingMode.HALF_UP);
    }
}
