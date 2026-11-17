using MedPoint.Api.Extensions;
using MedPoint.Service.Dtos.CartItems;
using MedPoint.Service.Exceptions;
using MedPoint.Service.Interfaces.ICartItemServices;
using Microsoft.AspNetCore.Authorization;
using Microsoft.AspNetCore.Mvc;

namespace MedPoint.Api.Controllers.CartItemControllers
{
    /// <summary>Cart of the signed-in user. The user id always comes from the JWT.</summary>
    [Authorize]
    public class CartItemController(ICartItemService itemService) : BaseController
    {
        private readonly ICartItemService itemService = itemService;

        [HttpGet("my")]
        public async Task<IActionResult> GetMyAsync(CancellationToken cancellationToken = default)
            => Ok(await itemService.GetByUserAsync(User.GetUserId(), cancellationToken));

        [HttpPost]
        public async Task<IActionResult> PostAsync(CartItemForCreationDto dto, CancellationToken cancellationToken = default)
        {
            dto.UserId = User.GetUserId();
            return Ok(await itemService.AddAsync(dto, cancellationToken));
        }

        [HttpGet("{id}")]
        public async Task<IActionResult> GetAsync(long id, CancellationToken cancellationToken = default)
        {
            var item = await itemService.GetByIdAsync(id, cancellationToken);
            EnsureOwner(item.UserId);
            return Ok(item);
        }

        [HttpDelete]
        public async Task<IActionResult> DeleteAsync(long id, CancellationToken cancellationToken = default)
        {
            var item = await itemService.GetByIdAsync(id, cancellationToken);
            EnsureOwner(item.UserId);
            return Ok(await itemService.RemoveAsync(id, cancellationToken));
        }

        /// <summary>Increase or decrease the count by one. Decreasing from 1 removes the item.</summary>
        [HttpPut]
        public async Task<IActionResult> PutAsync(CartItemForCreationDto dto, bool isIncreasing, CancellationToken cancellationToken = default)
        {
            dto.UserId = User.GetUserId();
            return Ok(await itemService.UpdateCartAsync(dto, isIncreasing, cancellationToken));
        }

        private void EnsureOwner(int userId)
        {
            if (userId != User.GetUserId() && !User.IsAdmin())
                throw new MedPointException(403, "Forbidden");
        }
    }
}
