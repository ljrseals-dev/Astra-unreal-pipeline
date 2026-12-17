#pragma once

#include "CoreMinimal.h"
#include "Components/ActorComponent.h"
#include "AstraIKComponent.generated.h"

UCLASS(ClassGroup=(Astra), meta=(BlueprintSpawnableComponent))
class ASTRARUNTIME_API UAstraIKComponent : public UActorComponent
{
    GENERATED_BODY()

public:
    UFUNCTION(BlueprintCallable, Category="Astra|IK")
    void SolveFootIK(float DeltaTime);

    UPROPERTY(EditAnywhere, Category="Astra|IK")
    FName LeftFootSocket = TEXT("ik_foot_l");

    UPROPERTY(EditAnywhere, Category="Astra|IK")
    FName RightFootSocket = TEXT("ik_foot_r");

    UPROPERTY(EditAnywhere, Category="Astra|IK")
    float TraceDistance = 50.f;
};
