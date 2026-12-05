
package service;

import model.CashFlow;
import org.junit.jupiter.api.Test;

import java.math.BigDecimal;
import java.time.LocalDate;
import java.util.List;

import static org.junit.jupiter.api.Assertions.*;

class BondPricingServiceTest {

    private final BondPricingService pricingService =
            new BondPricingService();

    @Test
    void shouldCalculateBondPriceCorrectly() {

        List<CashFlow> cashFlows = List.of(
                new CashFlow(
                        LocalDate.of(2027, 1, 1),
                        new BigDecimal("400.00"),
                        BigDecimal.ZERO
                ),
                new CashFlow(
                        LocalDate.of(2027, 7, 1),
                        new BigDecimal("400.00"),
                        new BigDecimal("10000.00")
                )
        );

        BigDecimal price = pricingService.calculateBondPrice(
                cashFlows,
                new BigDecimal("0.10"),
                2
        );

        assertEquals(
                new BigDecimal("9814.06"),
                price
        );
    }

    @Test
    void shouldRejectEmptyCashFlows() {

        assertThrows(
                IllegalArgumentException.class,
                () -> pricingService.calculateBondPrice(
                        List.of(),
                        new BigDecimal("0.08"),
                        2
                )
        );
    }

    @Test
    void shouldAcceptNegativeYield() {

        List<CashFlow> cashFlows = List.of(
                new CashFlow(
                        LocalDate.of(2027, 1, 1),
                        new BigDecimal("400.00"),
                        BigDecimal.ZERO
                ),
                new CashFlow(
                        LocalDate.of(2027, 7, 1),
                        new BigDecimal("400.00"),
                        new BigDecimal("10000.00")
                )
        );

        BigDecimal price = pricingService.calculateBondPrice(
                cashFlows,
                new BigDecimal("-0.02"),
                2
        );

        assertTrue(price.compareTo(BigDecimal.ZERO) > 0);
    }

    @Test
    void shouldRejectNullCashFlow() {

        List<CashFlow> cashFlows =
                java.util.Arrays.asList(
                        (CashFlow) null
                );

        assertThrows(
                IllegalArgumentException.class,
                () -> pricingService.calculateBondPrice(
                        cashFlows,
                        new BigDecimal("0.08"),
                        2
                )
        );
    }

    @Test
    void shouldRejectUnsortedCashFlows() {

        List<CashFlow> cashFlows = List.of(
                new CashFlow(
                        LocalDate.of(2027, 7, 1),
                        new BigDecimal("400.00"),
                        BigDecimal.ZERO
                ),
                new CashFlow(
                        LocalDate.of(2027, 1, 1),
                        new BigDecimal("400.00"),
                        new BigDecimal("10000.00")
                )
        );

        assertThrows(
                IllegalArgumentException.class,
                () -> pricingService.calculateBondPrice(
                        cashFlows,
                        new BigDecimal("0.08"),
                        2
                )
        );
    }
}
