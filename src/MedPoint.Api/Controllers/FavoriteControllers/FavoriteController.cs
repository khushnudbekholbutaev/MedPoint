using MedPoint.Api.Extensions;
using MedPoint.Service.Dtos.Favorites;
using MedPoint.Service.Exceptions;
using MedPoint.Service.Interfaces.IFavoriteServices;
using Microsoft.AspNetCore.Authorization;
using Microsoft.AspNetCore.Mvc;

namespace MedPoint.Api.Controllers.FavoriteControllers
{
    public class FavoriteController(IFavoriteService favoriteService) : BaseController
    {
        private readonly IFavoriteService favoriteService = favoriteService;

        [Authorize]
        [HttpPost]
        public async Task<IActionResult> PostAsync(FavoriteForCreationDto dto, CancellationToken cancellationToken = default)
        {
            dto.UserId = User.GetUserId();
            return Ok(await favoriteService.AddAsync(dto, cancellationToken));
        }

        [Authorize(Roles = "Admin")]
        [HttpGet]
        public async Task<IActionResult> GetAllAsync(CancellationToken cancellationToken = default)
            => Ok(await favoriteService.GetAllAsync(cancellationToken));

        [Authorize]
        [HttpGet("my")]
        public async Task<IActionResult> GetMyAsync(CancellationToken cancellationToken = default)
            => Ok(await favoriteService.GetByUserAsync(User.GetUserId(), cancellationToken));

        [Authorize]
        [HttpDelete("medication/{medicationId}")]
        public async Task<IActionResult> DeleteByMedicationAsync(int medicationId, CancellationToken cancellationToken = default)
            => Ok(await favoriteService.RemoveByMedicationAsync(User.GetUserId(), medicationId, cancellationToken));

        [Authorize(Roles = "Admin")]
        [HttpDelete]
        public async Task<IActionResult> DeleteAsync(long id, CancellationToken cancellationToken = default)
            => Ok(await favoriteService.RemoveAsync(id, cancellationToken));

        [HttpGet("MostLiked")]
        public async Task<IActionResult> GetPopularAsync(CancellationToken cancellationToken = default)
            => Ok(await favoriteService.GetMostLikedMedicationsAsync(cancellationToken));
    }
}
