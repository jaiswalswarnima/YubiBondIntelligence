
package service;

import java.math.BigDecimal;
import java.math.MathContext;
import java.math.RoundingMode;
import java.time.LocalDate;
import java.util.ArrayList;
import java.util.Collections;
import java.util.List;
import model.Bond;
import model.CashFlow;

public class CashFlowScheduler {

    private static final MathContext MC =
            new MathContext(20, RoundingMode.HALF_UP);

    public List<CashFlow> generateCashFlows(Bond bond) {

        if (bond == null) {
            throw new IllegalArgumentException("Bond cannot be null");
        }

        List<CashFlow> cashFlows = new ArrayList<>();

        int paymentsPerYear = bond.getPaymentsPerYear();
        int monthsBetweenPayments = 12 / paymentsPerYear;

        BigDecimal faceValue = bond.getFaceValue();
        BigDecimal couponRate = bond.getCouponRate();

        BigDecimal couponAmount = faceValue
                .multiply(couponRate, MC)
                .divide(BigDecimal.valueOf(paymentsPerYear), MC);

        LocalDate issueDate = bond.getIssueDate();
        LocalDate maturityDate = bond.getMaturityDate();

        long period = 1;

        while (true) {

            LocalDate paymentDate = issueDate.plusMonths(
                    period * monthsBetweenPayments
            );

            if (paymentDate.isAfter(maturityDate)) {
                throw new IllegalArgumentException(
                        "Maturity date does not align with payment schedule"
                );
            }

            BigDecimal principalAmount = BigDecimal.ZERO;

            if (paymentDate.equals(maturityDate)) {
                principalAmount = faceValue;
            }

            cashFlows.add(new CashFlow(
                    paymentDate,
                    couponAmount,
                    principalAmount
            ));

            if (paymentDate.equals(maturityDate)) {
                break;
            }

            period++;
        }

        return Collections.unmodifiableList(cashFlows);
    }
}
