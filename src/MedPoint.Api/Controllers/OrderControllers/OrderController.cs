using MedPoint.Api.Extensions;
using MedPoint.Api.Models;
using MedPoint.Service.Dtos.Orders;
using MedPoint.Service.Exceptions;
using MedPoint.Service.Interfaces.IOrderServices;
using Microsoft.AspNetCore.Authorization;
using Microsoft.AspNetCore.Mvc;

namespace MedPoint.Api.Controllers.OrderControllers
{
    [Authorize]
    public class OrderController(IOrderService orderService) : BaseController
    {
        private readonly IOrderService orderService = orderService;

        [Authorize(Roles = "Admin")]
        [HttpGet]
        public async Task<IActionResult> GetAllAsync(CancellationToken cancellationToken = default)
            => Ok(Success(await orderService.GetAllAsync(cancellationToken)));

        [HttpGet("my")]
        public async Task<IActionResult> GetMyAsync(CancellationToken cancellationToken = default)
            => Ok(Success(await orderService.GetByUserAsync(User.GetUserId(), cancellationToken)));

        [HttpGet("{id}")]
        public async Task<IActionResult> GetAsync([FromRoute(Name = "id")] long id, CancellationToken cancellationToken = default)
        {
            var order = await orderService.GetByIdAsync(id, cancellationToken);
            EnsureOwner(order.UserId);
            return Ok(Success(order));
        }

        /// <summary>Creates an order from everything in the signed-in user's cart.</summary>
        [HttpPost("checkout")]
        public async Task<IActionResult> CheckoutAsync(CancellationToken cancellationToken = default)
            => Ok(Success(await orderService.CheckoutAsync(User.GetUserId(), cancellationToken), 201));

        [Authorize(Roles = "Admin")]
        [HttpPost]
        public async Task<IActionResult> PostAsync([FromBody] OrderForCreationDto dto, CancellationToken cancellationToken = default)
            => Ok(Success(await orderService.AddAsync(dto, cancellationToken), 201));

        /// <summary>Cancels the order (it is kept, marked as canceled).</summary>
        [HttpDelete("{id}")]
        public async Task<IActionResult> DeleteAsync([FromRoute] int id, CancellationToken cancellationToken = default)
        {
            var order = await orderService.GetByIdAsync(id, cancellationToken);
            EnsureOwner(order.UserId);
            return Ok(await orderService.CancelOrderAsync(id, cancellationToken));
        }

        private void EnsureOwner(int userId)
        {
            if (userId != User.GetUserId() && !User.IsAdmin())
                throw new MedPointException(403, "Forbidden");
        }

        private static Response Success(object data, int status = 200)
            => new() { StatusCode = status, Message = "Success", Data = data };
    }
}
