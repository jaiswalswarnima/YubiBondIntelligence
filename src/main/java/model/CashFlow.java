
package model;

import java.math.BigDecimal;
import java.time.LocalDate;

public record CashFlow(
        LocalDate paymentDate,
        BigDecimal couponAmount,
        BigDecimal principalAmount) {

    public CashFlow {

        if (paymentDate == null) {
            throw new IllegalArgumentException(
                    "Payment date cannot be null");
        }

        if (couponAmount == null ||
                couponAmount.compareTo(BigDecimal.ZERO) < 0) {
            throw new IllegalArgumentException(
                    "Coupon amount cannot be null or negative");
        }

        if (principalAmount == null ||
                principalAmount.compareTo(BigDecimal.ZERO) < 0) {
            throw new IllegalArgumentException(
                    "Principal amount cannot be null or negative");
        }
    }

    public BigDecimal getTotalAmount() {
        return couponAmount.add(principalAmount);
    }
}
