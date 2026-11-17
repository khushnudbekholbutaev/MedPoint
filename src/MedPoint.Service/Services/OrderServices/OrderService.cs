using AutoMapper;
using Microsoft.EntityFrameworkCore;
using MedPoint.Data.DbContexts;
using MedPoint.Data.IRepositories;
using MedPoint.Domain.Entities.OrderDetails;
using MedPoint.Domain.Entities.Orders;
using MedPoint.Domain.Entities.Users;
using MedPoint.Domain.Enums;
using MedPoint.Service.Dtos.Orders;
using MedPoint.Service.Exceptions;
using MedPoint.Service.Interfaces.IOrderServices;

namespace MedPoint.Service.Services.OrderServices
{
    public class OrderService(
        IRepository<User> userRepository,
        IMapper mapper,
        AppDbContext context,
        IRepository<Order> orderRepository) : IOrderService
    {
        private readonly IRepository<User> userRepository = userRepository;
        private readonly IRepository<Order> orderRepository = orderRepository;
        private readonly IMapper mapper = mapper;
        private readonly AppDbContext context = context;

        public async Task<OrderForResultDto> AddAsync(OrderForCreationDto dto, CancellationToken cancellationToken = default)
        {
            var user = await userRepository.SelectAll()
                .AsNoTracking()
                .AnyAsync(o => o.Id == dto.UserId, cancellationToken);

            if (user is false)
                throw new MedPointException(404, "User with this ID is not found.");

            var mapped = mapper.Map<Order>(dto);
            mapped.OrderDate = DateTimeOffset.UtcNow;
            var result = await orderRepository.CreateAsync(mapped, cancellationToken);

            return mapper.Map<OrderForResultDto>(result);
        }

        /// <summary>
        /// Turns the user's cart into an order: one detail per cart item at the current price,
        /// stock is reduced and the cart is emptied. Runs in one transaction.
        /// </summary>
        public async Task<OrderForResultDto> CheckoutAsync(int userId, CancellationToken cancellationToken = default)
        {
            await using var transaction = await context.Database.BeginTransactionAsync(cancellationToken);

            var cartItems = await context.CartItems
                .Include(c => c.Medication)
                .Where(c => c.UserId == userId)
                .ToListAsync(cancellationToken);

            if (cartItems.Count == 0)
                throw new MedPointException(400, "Cart is empty.");

            var order = new Order
            {
                UserId = userId,
                OrderDate = DateTimeOffset.UtcNow,
                Details = new List<OrderDetail>()
            };

            foreach (var item in cartItems)
            {
                var medication = item.Medication;
                if (medication.Status != MedicationStatus.Active)
                    throw new MedPointException(400, $"{medication.MedicationName} is not available.");
                if (medication.Quantity < item.Count)
                    throw new MedPointException(400, $"Only {medication.Quantity} of {medication.MedicationName} left in stock.");

                medication.Quantity -= item.Count;
                if (medication.Quantity == 0)
                    medication.Status = MedicationStatus.Soldout;

                order.Details.Add(new OrderDetail
                {
                    MedicationId = medication.Id,
                    Quantity = item.Count,
                    Price = medication.Price,
                    Discount = 0
                });
            }

            context.Orders.Add(order);
            context.CartItems.RemoveRange(cartItems);
            await context.SaveChangesAsync(cancellationToken);
            await transaction.CommitAsync(cancellationToken);

            return await GetByIdAsync(order.Id, cancellationToken);
        }

        public async Task<IEnumerable<OrderForResultDto>> GetAllAsync(CancellationToken cancellationToken = default)
        {
            var orders = await orderRepository.SelectAll()
                .Include(o => o.Details)
                    .ThenInclude(d => d.Medication)
                .AsNoTracking()
                .OrderByDescending(o => o.Id)
                .ToListAsync(cancellationToken);

            return mapper.Map<IEnumerable<OrderForResultDto>>(orders);
        }

        public async Task<IEnumerable<OrderForResultDto>> GetByUserAsync(int userId, CancellationToken cancellationToken = default)
        {
            var orders = await orderRepository.SelectAll()
                .Include(o => o.Details)
                    .ThenInclude(d => d.Medication)
                .AsNoTracking()
                .Where(o => o.UserId == userId)
                .OrderByDescending(o => o.Id)
                .ToListAsync(cancellationToken);

            return mapper.Map<IEnumerable<OrderForResultDto>>(orders);
        }

        public async Task<OrderForResultDto> GetByIdAsync(long id, CancellationToken cancellationToken = default)
        {
            var order = await orderRepository.SelectAll()
                .Include(o => o.Details)
                    .ThenInclude(d => d.Medication)
                .AsNoTracking()
                .FirstOrDefaultAsync(o => o.Id == id, cancellationToken)
                ?? throw new MedPointException(404, "Order with this ID is not found.");

            return mapper.Map<OrderForResultDto>(order);
        }

        /// <summary>Marks the order as canceled and puts its items back in stock.</summary>
        public async Task<bool> CancelOrderAsync(int id, CancellationToken cancellationToken = default)
        {
            var order = await context.Orders
                .Include(o => o.Details)
                    .ThenInclude(d => d.Medication)
                .FirstOrDefaultAsync(o => o.Id == id, cancellationToken)
                ?? throw new MedPointException(404, "Order with this ID is not found.");

            if (order.IsCanceled)
                return true;

            order.IsCanceled = true;
            foreach (var detail in order.Details)
            {
                detail.Medication.Quantity += detail.Quantity;
                if (detail.Medication.Status == MedicationStatus.Soldout)
                    detail.Medication.Status = MedicationStatus.Active;
            }

            await context.SaveChangesAsync(cancellationToken);
            return true;
        }
    }
}
