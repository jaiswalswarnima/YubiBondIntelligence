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

        List<CashFlow> cashFlows = new ArrayList<>();

        int paymentsPerYear = bond.getPaymentsPerYear();
        int monthsBetweenPayments = 12 / paymentsPerYear;

        BigDecimal faceValue = bond.getFaceValue();
        BigDecimal couponRate = bond.getCouponRate();

        BigDecimal couponAmount = faceValue
                .multiply(couponRate, MC)
                .divide(BigDecimal.valueOf(paymentsPerYear), MC);

        LocalDate paymentDate = bond.getIssueDate();
        LocalDate maturityDate = bond.getMaturityDate();

        while (paymentDate.isBefore(maturityDate)) {

            paymentDate = paymentDate.plusMonths(monthsBetweenPayments);

            if (paymentDate.isAfter(maturityDate)) {
                throw new IllegalArgumentException(
                        "Maturity date does not align with payment schedule"
                );
            }

            BigDecimal principalAmount = BigDecimal.ZERO;

            if (paymentDate.equals(maturityDate)) {
                principalAmount = faceValue;
            }

            CashFlow flow = new CashFlow(
                    paymentDate,
                    couponAmount,
                    principalAmount
            );

            cashFlows.add(flow);
        }

        return Collections.unmodifiableList(cashFlows);
    }
}