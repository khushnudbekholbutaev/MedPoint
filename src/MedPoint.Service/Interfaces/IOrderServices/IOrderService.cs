using MedPoint.Service.Dtos.Orders;

namespace MedPoint.Service.Interfaces.IOrderServices
{
    public interface IOrderService
    {
        Task<bool> CancelOrderAsync(int orderId, CancellationToken cancellationToken = default);
        Task<OrderForResultDto> GetByIdAsync(long id, CancellationToken cancellationToken = default);
        Task<IEnumerable<OrderForResultDto>> GetAllAsync(CancellationToken cancellationToken = default);
        Task<IEnumerable<OrderForResultDto>> GetByUserAsync(int userId, CancellationToken cancellationToken = default);
        Task<OrderForResultDto> AddAsync(OrderForCreationDto dto, CancellationToken cancellationToken = default);
        Task<OrderForResultDto> CheckoutAsync(int userId, CancellationToken cancellationToken = default);
    }
}
